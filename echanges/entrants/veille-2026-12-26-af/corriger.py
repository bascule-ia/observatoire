"""26/12/2026 (af) : textes devenus faux (budgets, lois, accord-cadre, valeurs Eurostat 2026), d'après la passe l contre-relue
(relu-perimes.json, « garder / corriger »). Non appliqué : EVT-STA-B2 « selon les choix faits » (selon_un_choix) et les champs « état ».
Textes remplacés et nouveaux dans donnees.json. Aucune probabilité, estimation, seuil ni état changé.
Idempotent. Usage : python3 -I -B <ce fichier>
"""
import glob, hashlib, html, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
os.chdir(ICI + '/../../..')
E = json.load(open(ICI + '/donnees.json', encoding='utf-8'))['ajouts']
lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)
PRE = re.compile(r'^(Ferait (?:monter|baisser) : |Would (?:raise|lower) it: )')
EV = re.compile(r'EV[TP]-[A-Z0-9]+-[A-Z0-9]+')
JETON = re.compile(r'"(?:[^"\\]|\\.)*"|[{}]')
HORS = re.compile(r'\.csv$|exports-v11|audit-consequences|corrections-finales/|parcours/dossiers|observation-accords')


def donnees(t):
    """Remplace dans les chaînes d'un objet dont l'« id » ou le « code » (le plus proche) est l'événement visé."""
    pile, chaines, cle = [], [], None
    for m in JETON.finditer(t):
        s = m[0]
        if s == '{':
            pile.append([None]); cle = None
        elif s == '}':
            if pile:
                pile.pop()
        else:
            if t[m.end():m.end() + 3].lstrip().startswith(':'):
                cle = s
                continue
            if cle in ('"id"', '"code"') and pile and EV.fullmatch(s[1:-1]):
                pile[-1][0] = s[1:-1]
            chaines.append((m.start(), m.end(), list(pile)))
    for debut, fin, p in reversed(chaines):
        code = next((c[0] for c in reversed(p) if c[0]), None)
        s = v = t[debut:fin]
        for c, fr, nfr, _, _ in E:
            if c != code:
                continue
            for a, b in ((fr, nfr), (PRE.sub('', fr), PRE.sub('', nfr))):
                for asc in (False, True):
                    x, y = json.dumps(a, ensure_ascii=asc)[1:], json.dumps(b, ensure_ascii=asc)[1:]
                    if v.endswith(x) and not v.endswith(y):
                        v = v[:-len(x)] + y
        if v != s:
            t = t[:debut] + v + t[fin:]
    return t


for f in sorted(f for f in glob.glob('dist/**/*', recursive=True) if f.endswith(('.html', '.json', '.js')) and not HORS.search(f)):
    t = n = lire(f)
    if f.endswith('.html'):
        for c, fr, nfr, en, nen in E:
            if f.endswith('/' + c.lower() + '.html'):
                a, b = (en, nen) if f.startswith('dist/en/') else (fr, nfr)
                k = 0
                for enc in (lambda s: s, lambda s: html.escape(s, quote=False), html.escape):
                    if enc(b) + '<' in n:
                        k = 1
                        break
                    if enc(a) + '<' in n:
                        n, k = n.replace(enc(a) + '<', enc(b) + '<'), 1
                        break
                assert k, (f, a)
    else:
        n = donnees(n)
    if n != t:
        if f.endswith('.json'):
            json.loads(n.lstrip('\ufeff'))
        ecrire(f, n)

mem = json.load(open('traduction/memoire-en.json', encoding='utf-8'))
paires = []
for _, fr, nfr, en, nen in E:
    paires.append((nfr, nen))
    if PRE.sub('', fr) in mem['fr_en']:
        paires.append((PRE.sub('', nfr), PRE.sub('', nen)))
neuf = {a: b for a, b in paires if mem['fr_en'].get(a) != b}
if neuf:
    mem['fr_en'].update(neuf)
    json.dump(mem, open('traduction/memoire-en.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

h = hashlib.sha256(open('dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
p = 'dist/data/evaluations.json'
ecrire(p, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(p)))

# Nom « Bascule IA » : le logo des pages anglaises avait été traduit « AI ».
for f in ['dist/en.html'] + glob.glob('dist/en/**/*.html', recursive=True):
    t = lire(f)
    n = t.replace('>Bascule<span>AI</span></a>', '>Bascule<span>IA</span></a>')
    if n != t:
        ecrire(f, n)
