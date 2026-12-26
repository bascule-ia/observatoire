"""25/12/2026 (n) : écarts revérifiés à la source. Aucune probabilité, aucun seuil, aucun scénario nouveau. Idempotent.
Sources relues le 25/12/2026 : Energinet (en.energinet.dk, « temporary pause », 4/3/2026), ANS Nuclear News (basemat posé le 22 avril),
IEF (comparaison des rapports mensuels, 15/12), arXiv 2507.00909, 2510.27373 (et Crossref 10.1093/mnras/staf1902), 2510.15745.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-26-n/corriger.py
"""
import glob, hashlib, html, json, re

R = [
    ('Pour le Danemark, le lien avec les centres de données n\'est connu que par la presse.',
     'Pour le Danemark, la page officielle d\'Energinet cite notamment les centres de données.'),
    ('For Denmark, the link with data centres is known only from the press.',
     'For Denmark, Energinet\'s official page cites data centres among others.'),
    # DOC-VEI-0562
    ('grappe de 256 GPU dans un centre commercial,', 'grappe de 256 GPU dans un grand centre de données commercial (cloud),'),
    # DOC-VEI-0558
    ('La fondation du premier petit réacteur de Darlington est en place en mai 2026.', 'La fondation du premier petit réacteur de Darlington est en place depuis le 22 avril 2026.'),
    ('la fondation du petit réacteur de Darlington est posée en mai 2026', 'la fondation du petit réacteur de Darlington a été posée le 22 avril 2026'),
    ('the foundation of the Darlington small reactor was placed in May 2026', 'the foundation of the Darlington small reactor was placed on 22 April 2026'),
    # DOC-VEI-0555 : la page ne rattache les ruptures d'offre qu'aux prix
    (' Des ruptures d\'offre expliquent une partie du recul.', ''),
    (' Supply disruptions explain part of the fall.', ''),
    ('Le recul de 2026 vient en partie de ruptures d\'offre, pas seulement d\'un changement durable.',
     'La page n\'attribue pas le recul de la demande de 2026 à des ruptures d\'offre, et ne dit pas quelle part en serait durable.'),
    # DOC-VEI-0564
    ('Version acceptée du 03/11/2025 ; parution annoncée dans MNRAS en 2026.',
     'Version arXiv du 31/10/2025, acceptée par MNRAS le 24/10/2025 ; parue dans MNRAS (vol. 545, en ligne le 08/11/2025).'),
    # DOC-VEI-0525
    ('[mesuré] Le coût de cartographie par neurone', '[estimé] Le coût de cartographie par neurone'),
]
ENC = (lambda s: s, lambda s: html.escape(s, quote=True), lambda s: json.dumps(s, ensure_ascii=False)[1:-1])
fichiers = [f for motif in ('dist/**/*', 'referentiel/**/*.json', 'traduction/*.json',
                            'echanges/entrants/veille-2026-12-24/donnees.json', 'echanges/entrants/reexamen-2026-12-25/donnees.json')
            for f in glob.glob(motif, recursive=True) if f.endswith(('.html', '.json', '.js', '.csv'))]
compte = [0] * len(R)
dates = []
for f in sorted(set(fichiers)):
    t = t0 = open(f, encoding='utf-8', newline='').read()
    for i, (a, b) in enumerate(R):
        for e in ENC:
            if e(a) in t and not (e(a) in e(b)):
                compte[i] += t.count(e(a)); t = t.replace(e(a), e(b))
    # date de la version arXiv des chondrites : seulement près de ce document
    def date(m):
        autour = m.string[max(0, m.start() - 700):m.end() + 300]
        if '2510.27373' in autour or 'carbonaceous chondrites' in autour:
            dates.append(f); return '2025-10-31'
        return m.group()
    t = re.sub('2025-11-03', date, t)
    if t != t0:
        open(f, 'w', encoding='utf-8', newline='').write(t)
print('remplacements :', compte, '| dates :', len(dates), sorted(set(dates)))

lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)
ecrire('dist/data/scenarios.json', lire('referentiel/scenarios-top100.json').replace('\r\n', '\n').replace('\n', '\r\n'))
h = hashlib.sha256(open('dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
E = 'dist/data/evaluations.json'
ecrire(E, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(E)))
