"""23/12/2026 : sept réexamens de probabilité approuvés par Clément (jugement de Claude, révisable), FR et EN.
La référence V13 (evenements.csv, probabilités d'observatoire.json) reste inchangée ; seule la couche affichée change.
Usage, depuis la racine : python3 -I echanges/entrants/estimations-2026-12-23/reexaminer.py   (idempotent)
Ensuite : python3 -B echanges/outils/accueil_vivant.py"""
import csv, html, io, json, pathlib, re

R = pathlib.Path(__file__).resolve().parents[3]
D = R / 'dist'
DATE, CLE, V = '2026-12-23', 'rechiffrage_2026_12_23', '20261223b'
RTE = 'https://assets.rte-france.com/prod/public/2026-12/2026-12-02-dossier-fe-point-etape.pdf'
PAR = 'Jugement de Claude, révisable ; approuvé par Clément le 23/12/2026, non indépendant, pas une mesure.'

# id : (centrale, fourchette, motif FR, motif EN, ferait monter FR/EN, ferait baisser FR/EN ; None = inchangé)
N = {
 'POP-A1': (95, [88, 99], 'Eurostat : 19,1 % des 65-74 ans en 2026 (6,6 % en 2025), déjà au-dessus du seuil de 15 % qui sera lu à l’enquête 2027.',
            'Eurostat: 19.1% of 65-74 year-olds in 2026 (6.6% in 2025), already above the 15% threshold to be read in the 2027 survey.',
            (['Atteint : chiffre 2026 à 19,1 %, au-dessus de 10 %.'], ['Reached: 2026 figure at 19.1%, above 10%.']),
            (['Enquête 2027 sous 15 %.'], ['2027 survey below 15%.'])),
 'ORG-A1': (90, [80, 96], 'Eurostat : 27,5 % des entreprises de 10 à 49 personnes en 2026 (15 % en 2025), pour un seuil de 35 % en 2029.',
            'Eurostat: 27.5% of companies with 10 to 49 people in 2026 (15% in 2025), against a 35% threshold in 2029.',
            (['Atteint : enquête 2026 à 27,5 %, au-dessus de 22 %.'], ['Reached: 2026 survey at 27.5%, above 22%.']),
            (['Enquête 2027 sans progression (27,5 % ou moins).'], ['No progress in the 2027 survey (27.5% or less).'])),
 'EMP-T1': (92, [82, 97], 'Eurostat : 31,3 % des entreprises de 10 personnes ou plus en 2026 (18,2 % en 2025), pour un seuil de 40 % en 2029.',
            'Eurostat: 31.3% of companies with 10 or more people in 2026 (18.2% in 2025), against a 40% threshold in 2029.',
            (['Atteint : enquête TIC 2026 à 31,3 %, au-dessus de 28 %.', 'Intégration par défaut de l’IA dans les logiciels de gestion des petites entreprises.'],
             ['Reached: 2026 ICT survey at 31.3%, above 28%.', 'AI built in by default in small business management software.']),
            (['Enquête TIC 2027 sans progression (31,3 % ou moins).', 'Hausse des prix des outils ou restriction réglementaire d’usage.'],
             ['No progress in the 2027 ICT survey (31.3% or less).', 'Rising tool prices or regulatory restriction on use.'])),
 'POU-A1': (92, [82, 97], 'Eurostat : 54,6 % des 16-74 ans en 2026 (37,5 % en 2025), pour un seuil de 60 % en 2029.',
            'Eurostat: 54.6% of 16-74 year-olds in 2026 (37.5% in 2025), against a 60% threshold in 2029.',
            (['Atteint : enquête 2026 à 54,6 %, au-dessus de 45 %.'], ['Reached: 2026 survey at 54.6%, above 45%.']),
            (['Enquête 2027 sans progression (54,6 % ou moins).'], ['No progress in the 2027 survey (54.6% or less).'])),
 'ORG-A2': (45, [30, 60], 'Eurostat : l’écart atteint 45,5 points en 2026 (73 % contre 27,5 %), au-dessus du seuil le plus haut.',
            'Eurostat: the gap reaches 45.5 points in 2026 (73% against 27.5%), above the highest threshold.',
            (['Atteint : écart 2026 de 45,5 points, supérieur à 45.'], ['Reached: 2026 gap of 45.5 points, above 45.']),
            (['Écart 2027 inférieur à 40 points.'], ['2027 gap of less than 40 points.'])),
 'RES-T1': (80, [65, 90], 'RTE (2/12/2026) projette 11, 15 et 21 TWh en 2030 ; son champ (tous les centres) est plus large que celui de l’événement (plus de 1 GWh par an).',
            'RTE (2 December 2026) projects 11, 15 and 21 TWh in 2030; its scope (all centres) is wider than the event’s (more than 1 GWh a year).', None, None),
 'RES-T2': (85, [70, 93], 'RTE : 0,8 GW raccordés, 21 GW réservés, et environ 4,5 GW de grands centres mis en service d’ici fin 2030 (vision médiane).',
            'RTE: 0.8 GW connected, 21 GW reserved, and about 4.5 GW of large centres in service by the end of 2030 (median view).', None, None),
}
N = {'EVT-' + k: v for k, v in N.items()}
ISSUES = {  # centrale, basse, haute ; libellés de la référence V13
 'EVT-ORG-A2': {'Écart de 45 points ou plus': [45, 30, 60], 'Écart entre 36 et 44 points': [38, 25, 55], 'Écart de 35 points ou moins': [17, 8, 30]},
 'EVT-RES-T1': {'6 TWh ou plus': [80, 65, 90], '8 TWh ou plus': [55, 35, 70], '12 TWh ou plus': [25, 10, 40]},
 'EVT-RES-T2': {'1,5 GW ou plus': [85, 70, 93], '3 GW ou plus': [55, 35, 70]},
}
# Chances conditionnelles devenues contradictoires avec le nouveau chiffre : retirées de l'affichage.
SANS_CHOIX = ['EVT-ORG-A1', 'EVT-EMP-T1', 'EVT-RES-T1', 'EVT-RES-T2']
# Phrases « à réexaminer » du lot de veille du jour.
TEXTES = [
 ('cette estimation est à réexaminer. <a', 'les chiffres ont été relevés le 23/12/2026, avec retenue car ce champ est plus large. <a'),
 ('this estimate needs to be re-examined. <a', 'the figures were raised on 23 December 2026, with restraint because that scope is wider. <a'),
 ('dépasse ces seuils : cette estimation est à réexaminer.', 'dépasse ces seuils ; les chiffres ont été relevés le 23/12/2026.'),
 ('exceeds these thresholds: this estimate needs to be re-examined.', 'exceeds these thresholds; the figures were raised on 23 December 2026.'),
 (' : cette estimation est à réexaminer.', '.'),
 (': this estimate needs to be re-examined.', '.'),
]


def lire(p):
    return p.read_bytes().decode('utf-8')


def ecrire(p, s):
    if s != lire(p):
        p.write_bytes(s.encode('utf-8'))


def remplacer(s):
    for a, b in TEXTES:
        s = s.replace(a, b)
    return s


def pct(x, en):
    return f'{x}%' if en else f'{x} %'


# 1. Couche de corrections.
p = D / 'corrections-finales-data.js'
t = lire(p); i = t.index('{'); C, n = json.JSONDecoder().raw_decode(t[i:])
ref = json.loads(lire(D / 'exports-v13/observatoire.json'))['evenements']
avant = json.loads(lire(D / 'explorateur-horizontal-data.json'))['ev']
if CLE not in C:
    C[CLE] = {k: {'date': DATE, 'centrale': c, 'fourchette': f, 'ancienne_centrale': avant[k]['p'], 'ancienne_fourchette': avant[k]['r'],
                  'raison': fr, **({'sans_choix': True} if k in SANS_CHOIX else {})} for k, (c, f, fr, *_) in N.items()}
    C['seuils_rechiffres'].update(ISSUES)
    ecrire(p, t[:i] + json.dumps(C, ensure_ascii=False) + t[i + n:])
OLD = C[CLE]

# 2. Tables CSV : ajouts en fin de fichier, ancienne ligne marquée « remplacée ».
p = D / 'exports-v13/estimations_historique.csv'
s = lire(p); eol = '\r\n' if '\r\n' in s else '\n'
if ';2026-12-23;' not in s:
    lignes = s.rstrip('\r\n').split(eol)
    for k, (c, f, fr, *_) in N.items():
        ix = [j for j, l in enumerate(lignes) if l.startswith(k + ';')]
        col = lignes[ix[-1]].split(';')
        rang = int(col[1])
        col[9], col[10] = 'remplacée le 23 décembre 2026 (réexamen)', 'non : remplacée avant toute échéance'
        lignes[ix[-1]] = ';'.join(col)
        lignes.append(';'.join([k, str(rang + 1), DATE, 'V13', 'Claude (modèle d’IA), réexamen du 23/12 approuvé par Clément', str(c), str(f[0]), str(f[1]),
                                avant[k]['cf'], 'en vigueur : estimation de référence', 'à l’échéance', 'REEXAMEN-2026-12-23 : ' + fr.replace(';', ' ,')]))
    ecrire(p, eol.join(lignes) + eol)
p = D / 'exports-v13/estimations_reexaminees.csv'
s = lire(p); eol = '\r\n' if '\r\n' in s else '\n'
if ';2026-12-23;' not in s:
    s = s.rstrip('\r\n')
    for k, (c, f, fr, *_) in N.items():
        o = OLD[k]
        s += eol + ';'.join([k, DATE, str(o['ancienne_centrale']), str(c), str(f[0]), str(f[1]), '%d à %d' % tuple(o['ancienne_fourchette']),
                             fr.replace(';', ' ,'), PAR.replace(';', ' ,')])
    ecrire(p, s + eol)

# 3. Couche affichée (FR, EN, variante).
def motif(k, en):
    return ('Re-examination of 23 December 2026: ' + N[k][3]) if en else ('Réexamen du 23/12/2026 : ' + N[k][2])


def appliquer(x, k, en):
    c, f, fr, eng, up, dn = N[k]
    x['p'], x['r'], x['dt'] = c, f, DATE
    if x.get('is'):
        for issue, v in zip(x['is'], ISSUES[k].values()):
            issue['p'], issue['lo'], issue['hi'] = v
    if 'pour' not in x:  # couche anglaise allégée
        return
    if k in SANS_CHOIX:
        x['ch'] = []
    if up:
        x['up'], x['dn'] = up[en], dn[en]
    x['pour'] = [remplacer(y) for y in x['pour']]
    if k.split('-')[1] != 'RES' and motif(k, en) not in x['pour']:
        x['pour'].insert(0, motif(k, en))


couches = [(D / 'explorateur-horizontal-data.json', 0), (D / 'explorateur-horizontal-data-en.json', 1), (D / 'explorateur-horizontal-data.js', 0),
           (R / 'variantes/claude-2026-11-29/donnees.json', 0), (R / 'variantes/claude-2026-11-29/donnees.js', 0)]
H = {}
for p, en in couches:
    t = lire(p); i = t.index('{'); d, n = json.JSONDecoder().raw_decode(t[i:])
    brut = t[i:i + n]
    for k in N:
        appliquer(d['ev'][k], k, en)
    b = d['ev']['EVT-RES-B4']
    if 'pour' in b:
        b['pour'] = [remplacer(y) for y in b['pour']]
    sep = (',', ':') if '","' in brut[:5000] or '":"' in brut[:5000] else (', ', ': ')
    ecrire(p, t[:i] + json.dumps(d, ensure_ascii=False, separators=sep) + t[i + n:])
    if p.parent == D and p.suffix == '.json':
        H[en] = d['ev']

# 4. Pages d'événement et listes, FR et EN.
for en, base in enumerate((D / 'evenements', D / 'en/evenements')):
    for k in list(N) + ['EVT-RES-B4']:
        p = base / (k.lower() + '.html')
        s = remplacer(lire(p))
        if k == 'EVT-RES-B4':
            ecrire(p, s); continue
        c, f, fr, eng, up, dn = N[k]; x = H[en][k]; o = OLD[k]['ancienne_centrale']
        s = s.replace(('Observatory estimate: ' if en else 'Estimation de l’observatoire : ') + pct(o, en) + ',',
                      ('Observatory estimate: ' if en else 'Estimation de l’observatoire : ') + pct(c, en) + ',')
        lab = 'Estimated probability: <b>' if en else 'Probabilité estimée : <b>'
        fo = ('(judgement range %s to %s)' if en else '(fourchette de jugement %s à %s)') % (pct(f[0], en), pct(f[1], en))
        s, m = re.subn(re.escape(lab) + r'[^<]*</b> \([^)]*\)(.*?)\d\d/\d\d/2026</p>', lambda g: lab + pct(c, en) + '</b> ' + fo + g[1] + '23/12/2026</p>', s, count=1)
        assert m == 1, p
        s = re.sub(r'((?:estimation du|estimate of|estimate dated) )\d\d/\d\d/2026', r'\g<1>23/12/2026', s)
        for issue in x.get('is') or []:
            lib = html.escape(issue['s'], quote=True)
            s, m = re.subn(r'(<li>' + re.escape(lib) + r'(?: ?:) <b>)\d+( ?%</b>)', lambda g: g[1] + str(issue['p']) + g[2], s)
            assert m == 1, (p, lib)
        if k in SANS_CHOIX:
            s = re.sub(r'<h3>(?:Selon les choix faits|Depending on the choices made|According to the choices made)</h3><ul>.*?</ul><p class="fnote">.*?</p>', '', s, flags=re.S)
            assert not re.search(r'<li>(?:Si|S’il|If) [^<]*: ?<b>', s), p
        if up:
            sig = [('Would raise it: ' if en else 'Ferait monter : ') + y for y in up[en]] + [('Would lower it: ' if en else 'Ferait baisser : ') + y for y in dn[en]]
            old = list(re.finditer(r'<li>(?:Would raise it|Would lower it|Ferait monter|Ferait baisser) ?:.*?</li>', s))
            assert old, p
            s = s[:old[0].start()] + ''.join('<li>' + html.escape(y, quote=True) + '</li>' for y in sig) + s[old[-1].end():]
        if k.split('-')[1] != 'RES':
            li = '<li>' + html.escape(motif(k, en), quote=True) + '</li>'
            if li not in s:
                s, m = re.subn(r'(<h3>(?:Pourquoi ce chiffre|Why this figure)</h3><ul>)', lambda g: g[1] + li, s, count=1)
                assert m == 1, p
        ecrire(p, s)
    p = base / 'index.html'; s = lire(p)
    for k, v in N.items():
        s, m = re.subn(r'(/%s">[^<]*</a> · )\d+( ?%%)' % k.lower(), lambda g: g[1] + str(v[0]) + g[2], s)
        assert m == 1, (p, k)
    ecrire(p, s)

# 5. Bloc « Énergie » de l'accueil (texte fixe) et contrôle de l'arbre.
for page, paires in (('index.html', [('les estimations ci-dessous sont à réexaminer.', 'les estimations ci-dessous ont été relevées le 23/12/2026.'),
                                     ('6 TWh en 2030 : <b>70 %</b> ; 8 TWh : <b>35 %</b> ; 12 TWh : <b>10 %</b>', '6 TWh en 2030 : <b>80 %</b> ; 8 TWh : <b>55 %</b> ; 12 TWh : <b>25 %</b>')]),
                     ('en.html', [('the estimates below need to be re-examined.', 'the estimates below were raised on 23 December 2026.'),
                                  ('6 TWh in 2030: <b>70%</b> ; 8 TWh: <b>35%</b> ; 12 TWh: <b>10%</b>', '6 TWh in 2030: <b>80%</b> ; 8 TWh: <b>55%</b> ; 12 TWh: <b>25%</b>')])):
    s = lire(D / page)
    for a, b in paires:
        assert a in s or b in s, (page, a)
        s = s.replace(a, b)
    ecrire(D / page, s)
p = R / 'check-horizontal.cjs'
ecrire(p, lire(p).replace('const RC=id=>CF0.rechiffrage_2026_12_05', 'const RC=id=>CF0.rechiffrage_2026_12_23?.[id]?CF0.rechiffrage_2026_12_23[id]:CF0.rechiffrage_2026_12_05', 1)
       if 'CF0.rechiffrage_2026_12_23' not in lire(p) else lire(p))

# 6. Versions de cache.
NOMS = r'((?:explorateur-horizontal-data(?:-en)?|accueil-vivant-data(?:-en)?|corrections-finales-data|corrections-finales-lecture)\.js(?:on)?\?v=)2026\d{4}[a-z]'
for p in [*D.rglob('*.html'), *D.glob('*.js')]:
    s = lire(p)
    if '?v=' in s:
        s = re.sub(NOMS, r'\g<1>' + V, s)
        ecrire(p, s.replace("'.js?v=20261221a'", "'.js?v=%s'" % V))
p = R / 'echanges/outils/accueil_vivant_bloc.html'
ecrire(p, lire(p).replace("'.js?v=20261221a'", "'.js?v=%s'" % V))
print('ok')
