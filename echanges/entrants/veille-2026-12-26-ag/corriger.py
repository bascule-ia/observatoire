"""26/12/2026 (ag) : chiffres 2026 de la France (Eurostat), d'après la passe l contre-relue (relu-eurostat.json),
et mentions restées en français sur les pages anglaises (anglais.json).
Cartes de référence, grandeurs et phrases dans donnees.json. Aucune probabilité, estimation, seuil ni état changé ;
tables CSV non touchées. Idempotent. Usage : python3 -I -B <ce fichier>
"""
import glob, hashlib, html, json, os, re, subprocess, sys

ICI = os.path.dirname(os.path.abspath(__file__))
os.chdir(ICI + '/../../..')
D = json.load(open(ICI + '/donnees.json', encoding='utf-8'))
lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)
M = json.load(open('traduction/memoire-en.json', encoding='utf-8'))
mem = M['fr_en']
neuf, vus = {}, set()
HORS = re.compile(r'\.csv$|exports-v11|audit-consequences|corrections-finales/|parcours/dossiers|observation-accords')
EV = re.compile(r'EV[TP]-[A-Z0-9]+-[A-Z0-9]+')
JETON = re.compile(r'"(?:[^"\\]|\\.)*"|[{}]')

NFR, NEN = D['nace']
LIMS = D['limites']          # [fr, nouveau fr, [[en, nouveau en], ...]]
enc = lambda s, a: json.dumps(s, ensure_ascii=a)[1:-1]


def limite(s):
    for a, b, _ in LIMS:
        if b not in s:
            s = s.replace(a, b)
    return s


def phrase(s):
    return s if not s or s.endswith('.') else s + '.'


def limite_en(s):
    for _, _, paires in LIMS:
        for a, b in paires:
            if b not in s:
                s = s.replace(a, b)
    return s


def chaine_json(objet, cles, ancien, nouveau):
    """Remplace la valeur d'une des clés d'un objet JSON plat (texte) ; ancien=None : toute valeur."""
    def f(m):
        v = json.loads(m[2])
        if ancien is not None and v != ancien:
            return m[0]
        n = nouveau(v) if callable(nouveau) else nouveau
        return m[0] if n == v else m[1] + '"' + enc(n, '\\u' in m[2]) + '"'
    return re.sub(r'("(?:%s)"\s*:\s*)("(?:[^"\\]|\\.)*")' % cles, f, objet)


def cartes_et_grandeurs(t):
    def f(m):
        o = m[0]
        for c in D['cartes']:
            if '"%s"' % c['ref'] not in o or not any('"%s"' % enc(c['l0'], a) in o for a in (False, True)):
                continue
            o = chaine_json(o, 'l|libelle', c['l0'], c['l'])
            o = chaine_json(o, 'u|url', None, c['u'])
            if c['add']:
                o = chaine_json(o, 'lim|limite', None,
                                lambda v: v if NFR.strip() in v else phrase(limite(v)) + (NFR if v else NFR.strip()))
            if c['o']:
                o = chaine_json(o, 'o|source|organisme_ou_source', c['o'][0], c['o'][1])
            vus.add(c['l0'])
        for g in D['grandeurs']:
            if not re.search(r'"(?:v|valeur)"\s*:\s*"?%s"?\s*[,}\n]' % re.escape(g['v0_json']), o):
                continue
            if g['g0'] and not any('"%s"' % enc(g['g0'], a) in o for a in (False, True)):
                continue
            o = re.sub(r'("(?:v|valeur)"\s*:\s*"?)%s(?![\d.])' % re.escape(g['v0_json']), lambda m: m[1] + str(g['v']), o)
            o = chaine_json(o, 'g|libelle|grandeur', g['g0'], g['g'] or (lambda v: v.replace('2025)', '2026)')))
            o = chaine_json(o, 'note', None, g['n'])
            vus.add(str(g['v0']))
        return o
    return re.sub(r'\{[^{}]*\}', f, t)


def chaines_portees(t):
    """Phrases courtes : seulement dans l'objet de l'événement visé."""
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
        for c in D['chaines']:
            if c['ev'] and c['ev'] == code:
                v = remplacer(v, c['fr'], c['nfr'], c)
        if v != s:
            t = t[:debut] + v + t[fin:]
    return t


def remplacer(t, a, b, c=None):
    for f in (lambda s: enc(s, False), lambda s: enc(s, True), lambda s: s,
              lambda s: html.escape(s, quote=False), html.escape):
        x, y = f(a), f(b)
        if x in t and y not in t.replace(x, '') and (x not in y or y not in t):
            t = t.replace(x, y)
            vus.add(a)
    return t


def page(t, f, en):
    code = os.path.basename(f)[:-5].upper()
    for c in D['cartes']:
        a, b = (c['l0_en'], c['l_en']) if en else (c['l0'], c['l'])
        for x, y in ((html.escape(a), html.escape(b)), (a, b)):
            def bloc(m):
                s = m[0].replace(x, y, 1)
                s = (limite_en if en else limite)(s.replace('&#x27;', '’')).replace('’', '’')
                return s
            def bloc(m, x=x, y=y):
                s = m[0].replace(x, y, 1)
                for a_, b_, paires in LIMS:
                    for p, q in (paires if en else [[a_, b_]]):
                        for e in (lambda v: v, html.escape):
                            if e(q) not in s:
                                s = s.replace(e(p), e(q))
                add = html.escape(NEN if en else NFR)
                if c['add'] and add.strip() not in s:
                    k = max(s.rfind('</p>'), s.rfind('</span>'))
                    nu = re.search(r'class="?(?:fnote|lim)"?>[^<·]*$', s[:k])
                    avant = s[:k]
                    if nu and 'fnote' in nu[0]:
                        avant += ' ·'
                    elif not avant.endswith(('.', '>')):
                        avant += '.'
                    s = avant + add + s[k:]
                if c['o']:
                    s = s.replace('<p>%s · ' % c['o'][0], '<p>%s · ' % c['o'][1])
                vus.add(c['l0'])
                return s
            motif = r'(?:<p>[^<]{0,80}· |<li>)' + re.escape(x) + r'(?=[ <]).*?(?:</p></div>|</li>)'
            t = re.sub(motif, bloc, t)
    for g in D['grandeurs']:
        if code != g['ev']:
            continue
        lib = g['g_en'] if en else g['g']
        def li(m):
            if lib is None:
                tete = m[1].replace('2025)', '2026)')
            else:
                tete = lib + (': ' if en else ' : ')
            note = html.escape(g['n_en'] if en else g['n'])
            vus.add(str(g['v0']))
            return '<li>%s<b>%s</b>%s<span class="fnote"> · %s</span></li>' % (tete, g['v'], m[2], note)
        t = re.sub(r'<li>((?:(?!</li>).)*?)<b>%s</b>((?:(?!<span).)*<span class="fnote">\([^<]*\)</span>)(?:<span class="fnote">(?:(?!</span>).)*</span>)?</li>'
                   % re.escape(g['v0_json']), li, t)
    for c in D['chaines']:
        a, b = (c['en'], c['nen']) if en else (c['fr'], c['nfr'])
        if not a or (c['ev'] and (len(a) < 25) and code != c['ev']):
            continue
        t = remplacer(t, a, b)
    return t


for f in sorted(f for f in glob.glob('dist/**/*', recursive=True) if f.endswith(('.html', '.json', '.js')) and not HORS.search(f)):
    t = n = lire(f)
    if f.endswith('.html'):
        n = page(n, f, f == 'dist/en.html' or f.startswith('dist/en/'))
    else:
        anglais = f.endswith(('-en.json', '-en.js'))
        if not anglais:
            n = chaines_portees(cartes_et_grandeurs(n))
        for c in D['chaines']:
            a, b = (c['en'], c['nen']) if anglais else (c['fr'], c['nfr'])
            if a and not c['ev']:
                n = remplacer(n, a, b)
    if n != t:
        if f.endswith('.json'):
            json.loads(n.lstrip('\ufeff'))
        ecrire(f, n)

# Mémoire de traduction.
for c in D['cartes']:
    neuf[c['l']] = c['l_en']
for c in D['chaines']:
    if c['fr'] in mem or c['nen']:
        neuf[c['nfr']] = c['nen']
for g in D['grandeurs']:
    if g['g']:
        neuf[g['g']] = g['g_en']
    neuf[g['n']] = g['n_en']
for a, b in list(mem.items()):
    n = limite(a)
    if n != a:
        neuf[n] = limite_en(b)
for c in D['cartes']:
    for a, b in list(mem.items()):
        if a in D['anciennes_limites'] and c['add']:
            neuf[phrase(limite(a)) + NFR] = phrase(limite_en(b)) + NEN
neuf[NFR.strip()] = NEN.strip()
# Annotations restées en français sur les pages anglaises.
M['annotations'].update(D['annotations'])
mem.update(neuf)
json.dump(M, open('traduction/memoire-en.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, '-I', '-B', 'echanges/outils/traduire_en.py', 'dist'], check=True)

# Nom « Bascule IA » : la traduction le change sur les pages sans class="logo".
for f in ['dist/en.html'] + glob.glob('dist/en/**/*.html', recursive=True):
    t = lire(f)
    n = t.replace('>Bascule<b>AI</b></a>', '>Bascule<b>IA</b></a>').replace('>Bascule<span>AI</span></a>', '>Bascule<span>IA</span></a>')
    if n != t:
        ecrire(f, n)

h = hashlib.sha256(open('dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
p = 'dist/data/evaluations.json'
ecrire(p, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(p)))

manquants = [c['l0'] for c in D['cartes'] if c['l0'] not in vus] + [c['fr'] for c in D['chaines'] if c['fr'] not in vus] + [g['v0'] for g in D['grandeurs'] if str(g['v0']) not in vus]
print('non trouvés (normal à un second passage) :', len(manquants), manquants[:40])
