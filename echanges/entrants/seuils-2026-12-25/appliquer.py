"""25/12/2026 : deux changements approuvés par Clément (carte « Deux seuils à revoir »), jugement de Claude, révisable.
EVT-VAL-A3 30 % -> 80 % (seuil de 5 Md€ inchangé) ; EVT-EMP-A8 : seuils en milliers recalculés sur la base Insee révisée
(probabilités et règles -1 % / +2 % inchangées). Couche d'affichage et tables de lecture seulement : evenements.csv,
observatoire.json et les tables par seuil ou par choix gardent la référence V13. Idempotent.
Usage, depuis la racine : python3 -I -B echanges/entrants/seuils-2026-12-25/appliquer.py
Ensuite : python3 -B echanges/outils/accueil_vivant.py"""
import csv, html, io, json, pathlib, re

R = pathlib.Path(__file__).resolve().parents[3]
D = R / 'dist'
EXP = D / 'exports-v13'
DATE, FR_DATE, CLE, CLE_S, V = '2026-12-25', '25/12/2026', 'rechiffrage_2026_12_25', 'seuils_2026_12_25', '20261226s'
A3, A8 = 'EVT-VAL-A3', 'EVT-EMP-A8'
EUROSTAT = 'Eurostat bop_its6_det, 18/12/2026'
INSEE = 'https://www.insee.fr/fr/statistiques/fichier/9164251/T3_2026_ETE.xlsx'


def lire(p):
    return p.read_bytes().decode('utf-8')


def ecrire(p, s):
    if s != lire(p):
        p.write_bytes(s.encode('utf-8'))


# (français, anglais)
MOTIF = ('Réexamen du 25/12/2026 : déficit de 6,0 milliards en 2024 et 7,4 en 2025 (Eurostat, 18/12/2026), au-dessus du seuil de 5 milliards deux années de suite.',
         'Re-examination of 25 December 2026: deficit of 6.0 billion in 2024 and 7.4 billion in 2025 (Eurostat, 18/12/2026), above the 5 billion threshold two years running.')
POUR = ('Les importations de services informatiques montent : 25,5 milliards en 2024, 27,7 milliards en 2025.',
        'Imports of computer services are rising: 25.5 billion in 2024, 27.7 billion in 2025.')
CONTRE = [('Série volatile et fortement révisée : 2024 est passé de 2,9 à 6,0 milliards, et le déficit s’était réduit entre 2022 et 2023 (4,7 puis 4,3).',
           'Volatile and heavily revised series: 2024 went from 2.9 to 6.0 billion, and the deficit had narrowed between 2022 and 2023 (4.7 then 4.3).'),
          ('La part due à l’IA n’est pas mesurée.', 'The share due to AI is not measured.')]
BASE = ('Le déficit a atteint 5 milliards ou plus 2 années sur 11 (2015-2025) : 6,0 milliards en 2024 et 7,4 en 2025, contre 0,2 à 4,7 milliards de 2015 à 2023 (Eurostat, chiffres révisés le 18/12/2026).',
        'The deficit reached 5 billion or more in 2 years out of 11 (2015-2025): 6.0 billion in 2024 and 7.4 billion in 2025, against 0.2 to 4.7 billion from 2015 to 2023 (Eurostat, figures revised on 18/12/2026).')
UP = ('Déficit 2026 égal ou supérieur à celui de 2025 (7,4 milliards).', '2026 deficit equal to or above the 2025 one (7.4 billion).')
DN = ('Déficit repassé sous 5 milliards, par une nouvelle année ou par une révision d’Eurostat de 2024 ou 2025.',
      'Deficit back below 5 billion, in a new year or through a Eurostat revision of 2024 or 2025.')
SEUILS = {'Baisse de 1 % ou plus (≤ 30 320 milliers)': 'Baisse de 1 % ou plus (≤ 30 574 milliers)',
          'Hausse de 2 % ou plus (≥ 31 239 milliers)': 'Hausse de 2 % ou plus (≥ 31 500 milliers)'}
RAISON_S = 'Base du 2e trimestre 2026 révisée par l’Insee le 27/11/2026 : 30 882,7 milliers (30 626,3 auparavant). Règles -1 % / +2 % et probabilités inchangées.'

# Libellés de sources : code -> (valeur, ancienne valeur, ancien FR, nouveau FR, ancien EN, nouveau EN)
REFS = {
 'REF-STK-EMP-TOTAL-2021T2': ('29465.1', '29317.9', '29 317,9 milliers au 2e trimestre 2021 (29 465,1 après la révision Insee du 27/11/2026)',
   '29 465,1 milliers au 2e trimestre 2021 (série Insee révisée le 27/11/2026 ; auparavant 29 317,9)',
   '29,317.9 thousand in the second quarter of 2021 (29,465.1 after the Insee revision of 27/11/2026)',
   '29,465.1 thousand in the second quarter of 2021 (Insee series revised on 27/11/2026; previously 29,317.9)'),
 'REF-STK-EMP-TOTAL-2025T2': ('30843.5', '30579.2', '30 579,2 milliers au 2e trimestre 2025 (30 843,5 après la révision Insee du 27/11/2026)',
   '30 843,5 milliers au 2e trimestre 2025 (série Insee révisée le 27/11/2026 ; auparavant 30 579,2)',
   '30,579.2 thousand in the second quarter of 2025 (30,843.5 after the Insee revision of 27/11/2026)',
   '30,843.5 thousand in the second quarter of 2025 (Insee series revised on 27/11/2026; previously 30,579.2)'),
 'REF-STK-EMP-TOTAL-2026T2': ('30882.7', '30626.3',
   '30 626,3 milliers au 2e trimestre 2026 : +4,5 % en cinq ans, +0,2 % sur la dernière année (série révisée par l’Insee le 27/11/2026 : 30 882,7, soit +4,8 % et +0,1 % ; les seuils en milliers, calculés avant cette révision, ne sont pas encore réexaminés)',
   '30 882,7 milliers au 2e trimestre 2026 : +4,8 % en cinq ans, +0,1 % sur la dernière année (série Insee révisée le 27/11/2026 ; auparavant 30 626,3, soit +4,5 % et +0,2 %)',
   '30,626.3 thousand in the second quarter of 2026: +4.5% in five years, +0.2% over the last year (series revised by Insee on 27/11/2026: 30,882.7, i.e. +4.8% and +0.1%; the thresholds in thousands, computed before this revision, have not yet been reviewed)',
   '30,882.7 thousand in the second quarter of 2026: +4.8% in five years, +0.1% over the last year (Insee series revised on 27/11/2026; previously 30,626.3, i.e. +4.5% and +0.2%)'),
}
TEXTES = [(a, b) for v in REFS.values() for a, b in ((v[2], v[3]), (v[4], v[5]))] + [
 ('≤ 30 320 milliers', '≤ 30 574 milliers'), ('≥ 31 239 milliers', '≥ 31 500 milliers'),
 ('≤ 30,320 thousand', '≤ 30,574 thousand'), ('≥ 31,239 thousand', '≥ 31,500 thousand'),
 ('environ 306 000 emplois', 'environ 309 000 emplois'), ('environ 613 000 emplois', 'environ 618 000 emplois'),
 ('about 306,000 jobs', 'about 309,000 jobs'), ('about 613,000 jobs', 'about 618,000 jobs'),
 ('30,63 millions d’emplois au 2e trimestre 2026 (30,58 un an plus tôt)', '30,88 millions d’emplois au 2e trimestre 2026 (30,84 un an plus tôt)'),
 ('30.63 million jobs in Q2 2026 (30.58 a year earlier)', '30.88 million jobs in Q2 2026 (30.84 a year earlier)'),
]


def remplacer(s):
    for a, b in TEXTES:
        for f in (lambda x: x, lambda x: html.escape(x, quote=True), lambda x: json.dumps(x)[1:-1]):
            s = s.replace(f(a), f(b))
    return s


def grandeurs(s):  # seuils exprimés en milliers d'emplois
    for a, b in (('306.26', '308.83'), ('612.53', '617.65')):
        s = re.sub(r'((?:"v": ?|<b>))' + re.escape(a) + r'(?=[,<}])', r'\g<1>' + b, s)
        s = s.replace('<b>%s</b>' % a.replace('.', ','), '<b>%s</b>' % b.replace('.', ','))  # pages FR : virgule décimale
    return s


# 1. Couche de corrections.
p = D / 'corrections-finales-data.js'
t = lire(p); i = t.index('{'); C, n = json.JSONDecoder().raw_decode(t[i:])
if CLE not in C:
    C[CLE] = {A3: {'date': DATE, 'centrale': 80, 'fourchette': [65, 90], 'ancienne_centrale': 30, 'ancienne_fourchette': [15, 45],
                   'raison': MOTIF[0].split(' : ', 1)[1], 'sans_choix': True}}
    C[CLE_S] = {A8: {'date': DATE, 'raison': RAISON_S, 'anciens_seuils': list(SEUILS), 'nouveaux_seuils': list(SEUILS.values())}}
    C.setdefault('seuils_libelles', {})[A8] = SEUILS
    C.setdefault('faits', {}).setdefault(A3, {})['base'] = BASE[0]
    ecrire(p, t[:i] + json.dumps(C, ensure_ascii=False) + t[i + n:])

# 2. Lecture des corrections (parcours, historique, reconstruction).
p = D / 'corrections-finales-lecture.js'
s = lire(p)
if CLE not in s:
    for a, b in (('const d=f.rechiffrage_2026_12_23?.[id];', 'const d=f.%s?.[id]||f.rechiffrage_2026_12_23?.[id];' % CLE),
                 ('function historique(e){', "function historique(e){const h=historique6(e),n=f.%s?.[e.id],t=f.%s?.[e.id];if(t)return [{date:t.date,version:'seuils recalculés le 25 décembre 2026',statut_de_la_ligne:'probabilités inchangées',motif:t.raison+' Anciens seuils : '+t.anciens_seuils.join(' ; ')},...h];if(!n)return h;const a=n.ancienne_fourchette;return [{date:n.date,version:'réexamen du 25 décembre 2026',estimateur:'Claude ; approuvé par Clément',centrale_pct:n.centrale,basse_pct:n.fourchette[0],haute_pct:n.fourchette[1],statut_de_la_ligne:'en vigueur',motif:n.raison},...h.map(x=>x.statut_de_la_ligne&&/^en vigueur/.test(x.statut_de_la_ligne)?{...x,statut_de_la_ligne:'remplacée le 25 décembre 2026 ('+n.ancienne_centrale+' %%, '+a.join(' à ')+' %%)'}:x)];}\nfunction historique6(e){" % (CLE, CLE_S))):
        assert a in s, a
        s = s.replace(a, b, 1)
    ecrire(p, s)
p = R / 'check-horizontal.cjs'
s = lire(p)
if CLE not in s:
    a = 'const RC=id=>CF0.rechiffrage_2026_12_23?.[id]?'
    assert a in s
    ecrire(p, s.replace(a, 'const RC=id=>CF0.%s?.[id]?CF0.%s[id]:CF0.rechiffrage_2026_12_23?.[id]?' % (CLE, CLE), 1))


# 3. Tables CSV : seules les lignes touchées sont réécrites.
def lignes_csv(f, modifier, ajouts=()):
    src = lire(f); eol = '\r\n' if '\r\n' in src else '\n'
    parts = src.splitlines(keepends=True)
    r = csv.reader(parts, delimiter=';')
    champs = [c.lstrip('\ufeff') for c in next(r)]
    out, fait = parts[:r.line_num], r.line_num

    def texte(vals):
        o = io.StringIO(newline='')
        csv.writer(o, delimiter=';', lineterminator=eol).writerow(vals)
        return o.getvalue()
    for row in r:
        brut, fait = ''.join(parts[fait:r.line_num]), r.line_num
        d = dict(zip(champs, row)); m = modifier(dict(d))
        out.append(brut if m == d else texte([m[c] for c in champs]))
    ecrire(f, ''.join(out) + ''.join(texte(a) for a in ajouts))


p = EXP / 'estimations_historique.csv'
if ';%s;' % DATE not in ''.join(l for l in lire(p).splitlines() if l.startswith((A3 + ';', A8 + ';'))):
    anciens = {r['evenement']: r for r in csv.DictReader(lire(p).lstrip('\ufeff').splitlines(), delimiter=';') if r['evenement'] in (A3, A8)}

    def marquer(r):
        if r['evenement'] in anciens and r['rang'] == anciens[r['evenement']]['rang']:
            r['statut_de_la_ligne'] = 'remplacée le 25 décembre 2026 (%s)' % ('réexamen' if r['evenement'] == A3 else 'seuils recalculés')
            r['compte_dans_une_mesure_de_reussite'] = 'non : remplacée avant toute échéance'
        return r
    neuf = []
    for k, vals, note in ((A3, ('80', '65', '90'), 'REEXAMEN-2026-12-25 : ' + MOTIF[0].split(' : ', 1)[1]),
                          (A8, None, 'SEUILS-2026-12-25 : anciens seuils %s. %s' % (' et '.join(SEUILS), RAISON_S))):
        o = anciens[k]
        vals = vals or (o['centrale_pct'], o['basse_pct'], o['haute_pct'])
        neuf.append([k, str(int(o['rang']) + 1), DATE, 'V13', 'Claude (modèle d’IA), réexamen du 25/12 approuvé par Clément', *vals,
                     o['confiance'], 'en vigueur : estimation de référence', 'à l’échéance', note.replace(';', ' ,')])
    lignes_csv(p, marquer, neuf)
p = EXP / 'estimations_reexaminees.csv'
if not any(l.startswith(A3 + ';' + DATE) for l in lire(p).splitlines()):
    lignes_csv(p, lambda r: r, [[A3, DATE, '30', '80', '65', '90', '15 à 45', MOTIF[0].split(' : ', 1)[1],
                                  'Jugement de Claude, révisable , approuvé par Clément le 25/12/2026, non indépendant, pas une mesure.']])


def sources(r):
    v = REFS.get(r.get('code'))
    if not v:
        return r
    neuf, vieux = v[0], v[1]
    if 'valeur' in r and r['valeur'] == vieux:
        r['valeur'] = neuf
        r['limite'] = r['limite'].split(' Série révisée')[0] + ' Valeur remplacée le 25/12/2026 après la révision Insee du 27/11/2026 ; ancienne valeur : %s (édition du %s).' % (vieux, r['date_publication'])
        r['date_publication'], r['url'], r['fichier'] = '2026-11-27', INSEE, ''
        r['repere_dans_le_fichier'] = 'feuille « NIVEAU », ligne 74, trimestre ' + r['date_ou_periode']
    if 'libelle' in r:
        r['libelle'] = r['libelle'].replace(v[2], v[3]); r['url'] = INSEE
        if 'fichier' in r:
            r['fichier'] = ''
    return r


lignes_csv(EXP / 'sources_references.csv', sources)
lignes_csv(EXP / 'evenement_sources.csv', sources)


def impacts(r):
    if r['evenement'] == A8:
        r['valeur'] = {'306.26': '308.83', '612.53': '617.65', '1990.0': '2007.4'}.get(r['valeur'], r['valeur'])
    return r


lignes_csv(EXP / 'impacts_chiffres.csv', impacts)

# 4. Libellés dans les fichiers affichés (référence V13, audits et dossiers historiques exclus).
HORS = re.compile(r'exports-v1|atlas-v1|audit-consequences|corrections-finales[/.-]|parcours/dossiers')
for p in [*D.rglob('*.html'), *D.glob('*.js'), *D.glob('*.json'), R / 'variantes/claude-2026-11-29/donnees.json', R / 'variantes/claude-2026-11-29/donnees.js']:
    if not HORS.search(str(p.relative_to(R))):
        ecrire(p, grandeurs(remplacer(lire(p))))

# 5. Couche affichée de EVT-VAL-A3.
H = {}
for p, en in ((D / 'explorateur-horizontal-data.json', 0), (D / 'explorateur-horizontal-data-en.json', 1), (D / 'explorateur-horizontal-data.js', 0),
              (R / 'variantes/claude-2026-11-29/donnees.json', 0), (R / 'variantes/claude-2026-11-29/donnees.js', 0)):
    t = lire(p); i = t.index('{'); d, n = json.JSONDecoder().raw_decode(t[i:]); brut = t[i:i + n]
    x = d['ev'][A3]
    x['p'], x['r'] = 80, [65, 90]
    if 'dt' in x:
        x['dt'] = DATE
    if 'pour' in x:
        x['ch'] = []
        if MOTIF[en] not in x['pour']:
            x['pour'] = [MOTIF[en]] + x['pour'] + [POUR[en]]
            x['contre'] = x['contre'] + [c[en] for c in CONTRE]
        x['up'], x['dn'] = [UP[en]], [DN[en]]
    sep = (',', ':') if '":"' in brut[:5000] else (', ', ': ')
    ecrire(p, t[:i] + json.dumps(d, ensure_ascii=False, separators=sep) + t[i + n:])
    if p.parent == D and p.suffix == '.json':
        H[en] = d['ev']


# 6. Pages de l'événement et listes, FR et EN.
def pct(x, en):
    return f'{x}%' if en else f'{x} %'


li = lambda s: '<li>' + html.escape(s, quote=True) + '</li>'
for en, base in enumerate((D / 'evenements', D / 'en/evenements')):
    p = base / 'evt-val-a3.html'; s = lire(p)
    tete = 'Observatory estimate: ' if en else 'Estimation de l’observatoire : '
    s = s.replace(tete + pct(30, en) + ',', tete + pct(80, en) + ',')
    lab = 'Estimated probability: <b>' if en else 'Probabilité estimée : <b>'
    fo = ('(judgement range %s to %s)' if en else '(fourchette de jugement %s à %s)') % (pct(65, en), pct(90, en))
    s, m = re.subn(re.escape(lab) + r'[^<]*</b> \([^)]*\)(.*?)\d\d/\d\d/2026</p>', lambda g: lab + pct(80, en) + '</b> ' + fo + g[1] + FR_DATE + '</p>', s, count=1)
    assert m == 1, p
    s = re.sub(r'((?:estimation du|estimate of|estimate dated) )\d\d/\d\d/2026', r'\g<1>' + FR_DATE, s)
    s = re.sub(r'<h3>(?:Selon les choix faits|Depending on the choices made)</h3><ul>.*?</ul><p class="fnote">.*?</p>', '', s, flags=re.S)
    s, m = re.subn(r'(<h3>(?:Point de départ|Starting point)</h3><p>).*?(</p>)', lambda g: g[1] + html.escape(BASE[en], quote=True) + g[2], s, count=1)
    assert m == 1, p
    if li(MOTIF[en]) not in s:
        for titre, avant, apres in (('Why this figure' if en else 'Pourquoi ce chiffre', [MOTIF[en]], [POUR[en]]),
                                    ('What weighs against' if en else 'Ce qui va contre', [], [c[en] for c in CONTRE])):
            s, m = re.subn(r'(<h3>%s</h3><ul>)(.*?)(</ul>)' % titre, lambda g: g[1] + ''.join(map(li, avant)) + g[2] + ''.join(map(li, apres)) + g[3], s, count=1, flags=re.S)
            assert m == 1, (p, titre)
    old = list(re.finditer(r'<li>(?:Would raise it|Would lower it|Ferait monter|Ferait baisser) ?:.*?</li>', s))
    assert old, p
    s = s[:old[0].start()] + li(('Would raise it: ' if en else 'Ferait monter : ') + UP[en]) + li(('Would lower it: ' if en else 'Ferait baisser : ') + DN[en]) + s[old[-1].end():]
    ecrire(p, s)
    p = base / 'index.html'; s = lire(p)
    s, m = re.subn(r'(/evt-val-a3">[^<]*</a> · )\d+( ?%)', lambda g: g[1] + '80' + g[2], s)
    assert m == 1, p
    ecrire(p, s)

# 7. Mémoire de traduction, mouvements de l'accueil, versions de cache.
p = R / 'traduction/memoire-en.json'
mem = json.loads(lire(p))
neuf = dict([MOTIF, POUR, *CONTRE, BASE, UP, DN] + [(v[3], v[5]) for v in REFS.values()])
if any(mem['fr_en'].get(a) != b for a, b in neuf.items()):
    mem['fr_en'].update(neuf)
    p.write_bytes(json.dumps(mem, ensure_ascii=False, indent=1).encode('utf-8') + (b'\n' if p.read_bytes().endswith(b'\n') else b''))
p = R / 'echanges/outils/accueil_vivant.py'
s = lire(p)
if "'j': '%s'})\ncur" % DATE not in s:
    s = s.replace('cur = {x[', "mv.append({'id': '%s', 't': d['ev']['%s']['t'], 'de': 30, 'a': 80, 'j': '%s'})\ncur = {x[" % (A3, A3, DATE), 1)
    ecrire(p, s)
NOMS = r'((?:explorateur-horizontal-data(?:-en)?|accueil-vivant-data(?:-en)?|corrections-finales-data|corrections-finales-lecture)\.js(?:on)?\?v=)2026\d{4}[a-z]'
for p in [*D.rglob('*.html'), *D.glob('*.js')]:
    s = lire(p)
    if '?v=' in s:
        ecrire(p, re.sub(r"('\.js\?v=)2026\d{4}[a-z]'", r"\g<1>" + V + "'", re.sub(NOMS, r'\g<1>' + V, s)))
p = R / 'echanges/outils/accueil_vivant_bloc.html'
ecrire(p, re.sub(r"('\.js\?v=)2026\d{4}[a-z]'", r"\g<1>" + V + "'", lire(p)))
print('ok')
