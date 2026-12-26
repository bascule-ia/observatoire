"""25/12/2026 (r) : textes « Pourquoi ces chiffres » (et deux signaux) corrigés d'après la contre-relecture et la passe SC-121 à 181.
Ancienne valeur conservée (corrections.json, champ « changes » du référentiel). Aucune probabilité, aucun état d'événement, aucun scénario nouveau.
Idempotent. Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-26-r/segments.py puis corriger.py
"""
import csv, hashlib, html, io, json, os, re, subprocess
ICI = os.path.dirname(os.path.abspath(__file__))
os.chdir(ICI + '/../../..')
C = json.load(open(ICI + '/corrections.json', encoding='utf-8'))
lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)
ENC = (lambda s: s, lambda s: html.escape(s, quote=True), lambda s: html.escape(s, quote=False), lambda s: json.dumps(s, ensure_ascii=False)[1:-1])
PAIRES = [(c['ancien'], c['fr']) for c in C] + [(c['ancien_en'], c['en']) for c in C if c.get('ancien_en') and c['ancien_en'] != c['ancien']]
# Dans les pages, la fin « Les quatre fiches SC-147 à SC-150 » porte des liens : on remplace aussi le début seul.
for c in C:
    for a, b, fin in ((c['ancien'], c['fr'], ' Les quatre fiches'), (c['ancien_en'], c['en'], ' The four files')):
        if fin in a:
            PAIRES.append((a.split(fin)[0], b.split(fin)[0]))
PAIRES.sort(key=lambda p: -len(p[0]))


def remplacer(t):
    for a, b in PAIRES:
        for e in ENC:
            if e(a) in t and e(b) not in t:
                t = t.replace(e(a), e(b))
    return t


# 1. Référentiel et copie publiée
P = 'referentiel/scenarios-top100.json'
data = json.load(open(P, encoding='utf-8'))
fige = lambda: json.dumps([[e.get(k) for k in ('id', 'rank', 'probability', 'tracking')] + [{k: v for k, v in (e.get('observatory_estimate') or {}).items() if not k.startswith('why')}] for e in data['entries']])
avant, faits = fige(), []


def parcourir(o):
    if isinstance(o, dict):
        return {k: v if k in ('changes', 'changelog') else parcourir(v) for k, v in o.items()}
    if isinstance(o, list):
        return [parcourir(v) for v in o]
    if isinstance(o, str):
        for a, b in PAIRES:
            if a in o and b not in o:
                o = o.replace(a, b)
    return o


for i, e in enumerate(data['entries']):
    n = parcourir(e)
    if n != e:
        anciens = [c['ancien'] for c in C if c['ancien'] in json.dumps(e, ensure_ascii=False).replace('\\"', '"')]
        n.setdefault('changes', []).append({'date': '2026-12-25', 'by': 'Claude (Anthropic), passe du 25/12, lot r, source relue',
                                            'what': 'Texte corrigé. Ancienne formulation : « ' + ' » / « '.join(anciens) + ' »'})
        data['entries'][i] = n; faits.append(e['id'])
assert avant == fige()
if faits:
    txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    open(P, 'w', encoding='utf-8').write(txt)
    ecrire('dist/data/scenarios.json', txt.replace('\n', '\r\n'))
print('scénarios', faits)

# 2. Autres fichiers publiés
EXCLUS = {'dist/exports-v13/evenements.csv', 'dist/data/scenarios.json'}
for f in subprocess.run(['git', 'ls-files', 'dist'], capture_output=True, text=True).stdout.split():
    if f in EXCLUS or not f.endswith(('.html', '.json', '.js', '.csv', '.md', '.txt')):
        continue
    src = t = lire(f)
    if f.endswith('.csv'):
        bom = '\ufeff' if src.startswith('\ufeff') else ''
        L = list(csv.reader(io.StringIO(src[len(bom):], newline=''), delimiter=';'))
        M = [[remplacer(x) for x in l] for l in L]
        if M != L:
            out = io.StringIO(newline='')
            csv.writer(out, delimiter=';', lineterminator='\r\n' if '\r\n' in src else '\n').writerows(M)
            ecrire(f, bom + out.getvalue())
        continue
    t = remplacer(t)
    if t != src:
        ecrire(f, t)

# 3. Mémoire de traduction, puis pages anglaises
M = 'traduction/memoire-en.json'
mem = json.load(open(M, encoding='utf-8'))
for c in C:
    mem['fr_en'][c['fr']] = c['en']
json.dump(mem, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
subprocess.run(['python3', '-B', 'echanges/outils/traduire_en.py', 'dist'], check=True)

X = json.load(open('echanges/entrants/veille-2026-12-26-q/traductions.json', encoding='utf-8'))
for f in subprocess.run(['git', 'ls-files', 'dist/en', 'dist/en.html'], capture_output=True, text=True).stdout.split():
    if f.endswith('.html'):  # comme au lot q : le logo est un nom, les libellés de liens externes restent en anglais
        t = lire(f)
        u = t.replace('Bascule<b>AI</b>', 'Bascule<b>IA</b>')
        for fr in ('Consulter la source', 'Source du suivi', 'Source de cette probabilité'):
            u = u.replace('>%s</a>' % fr, '>%s</a>' % X['fr_en'][fr])
        if u != t:
            ecrire(f, u)

P = 'dist/data/evaluations.json'
h = hashlib.sha256(open('dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
ecrire(P, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(P)))
