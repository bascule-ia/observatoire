"""25/12/2026 (q) : corrections revérifiées à la source et français resté sur les pages anglaises.
Ancienne valeur conservée (corrections.json, champ « changes » du référentiel). Aucune probabilité, aucun scénario nouveau.
dist/exports-v13/evenements.csv n'est pas touché (table des estimations). Idempotent.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-26-q/corriger.py
"""
import csv, hashlib, html, io, json, os, re, subprocess
ICI = os.path.dirname(os.path.abspath(__file__))
os.chdir(ICI + '/../../..')
C = json.load(open(ICI + '/corrections.json', encoding='utf-8'))
lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)
ENC = (lambda s: s, lambda s: html.escape(s, quote=True), lambda s: html.escape(s, quote=False), lambda s: json.dumps(s, ensure_ascii=False)[1:-1])
PAIRES = [(c['ancien'], c['fr']) for c in C] + [(c['ancien_en'], c['en']) for c in C if c.get('ancien_en') and c['ancien_en'] != c['ancien']]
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
        n.setdefault('changes', []).append({'date': '2026-12-25', 'by': 'Claude (Anthropic), passe du 25/12, lot q, source relue',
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

# 3. Source européenne de l'événement EVP-PMC2-A1
URL = 'https://openai.com/index/chatgpt-ads-expands-across-europe/'
S = 'dist/exports-v13/evenement_sources.csv'
t = lire(S)
if 'PUB-PMC-010' not in t:
    assert t.endswith('\n')
    ecrire(S, t + 'EVP-PMC2-A1;source du constat;PUB-PMC-010;ChatGPT Ads expands across Europe (18/08/2026, mise à jour du 31/08);OpenAI;déclaration de l\'entreprise;"Déclaré par l\'entreprise ; 31 marchés européens, dont la France.";' + URL + ';' + ('\r\n' if t.endswith('\r\n') else '\n'))
for f, titre, note in (('dist/evenements/evp-pmc2-a1.html', 'annonce du 18 août 2026, mise à jour le 31 août', 'déclaration de l\'entreprise · 31 marchés européens, dont la France.'),
                       ('dist/en/evenements/evp-pmc2-a1.html', 'announced 18 August 2026, updated 31 August', 'company statement · 31 European markets, including France.')):
    t = lire(f)
    if URL not in t:
        i = t.index('<h2>Sources</h2>'); j = t.index('</div></section>', i)
        t = t[:j] + '<div class="tracking"><p><a href="%s" target="_blank" rel="noopener">OpenAI · ChatGPT Ads expands across Europe · %s</a></p><p class="fnote">%s</p></div>' % (URL, titre, html.escape(note, quote=False)) + t[j:]
        t = t.replace('>6 sources,', '>7 sources,')
        ecrire(f, t)

# 4. Français resté sur les pages anglaises
X = json.load(open(ICI + '/traductions.json', encoding='utf-8'))
M = 'traduction/memoire-en.json'
mem = json.load(open(M, encoding='utf-8'))
for c in C:
    mem['fr_en'][c['fr']] = c['en']
mem['fr_en'].update(X['fr_en'])
mem.setdefault('annotations', {}).update(X['annotations'])
json.dump(mem, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, L in X['pages'].items():
    t = lire(f)
    for fr, en in L:
        for e in ENC:
            t = t.replace(e(fr), html.escape(en, quote=True))
    ecrire(f, t)
f = 'dist/en/scenarios/sc-004.html'
t = lire(f)
bloc = ''.join('<p>%s</p>' % html.escape(s, quote=True) for s in X['sc004_contre'] if html.escape(s, quote=True) not in t)
if bloc:
    i = t.index('<p>2026-12-23 · Analysis of 2.5 million papers')
    ecrire(f, t[:i] + bloc + t[i:])
subprocess.run(['python3', '-B', 'echanges/outils/traduire_en.py', 'dist'], check=True)
for f in subprocess.run(['git', 'ls-files', 'dist/en', 'dist/en.html'], capture_output=True, text=True).stdout.split():
    if f.endswith('.html'):  # le logo « Bascule IA » est un nom : la mémoire ne le traduit pas
        t = lire(f)
        u = t.replace('Bascule<b>AI</b>', 'Bascule<b>IA</b>')
        for fr in ('Consulter la source', 'Source du suivi', 'Source de cette probabilité'):  # libellés dans un lien externe
            u = u.replace('>%s</a>' % fr, '>%s</a>' % X['fr_en'][fr])
        if u != t:
            ecrire(f, u)

P = 'dist/data/evaluations.json'
h = hashlib.sha256(open('dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
ecrire(P, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(P)))
