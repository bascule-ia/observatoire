"""26/12/2026 (aj) : défauts relevés par la contre-relecture des lots (ag) à (ai) : textes et ligne « État » restés à 2025
(Eurostat relu à la source), résultat de la Banque mondiale complété, précisions de pièces (ah), titre d'article,
auteurs et titres anglais, un lien mort. Aucune probabilité, estimation, seuil ni état changé ; tables des estimations
non touchées. Idempotent. Usage : python3 -I -B <ce fichier>
"""
import glob, hashlib, html, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
os.chdir(ICI + '/../../..')
D = json.load(open(ICI + '/donnees.json', encoding='utf-8'))
lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)
ENC = (lambda s: s, lambda s: json.dumps(s, ensure_ascii=False)[1:-1], lambda s: json.dumps(s, ensure_ascii=True)[1:-1],
       lambda s: html.escape(s, quote=False), html.escape)
JETON = re.compile(r'"(?:[^"\\]|\\.)*"|[{}]')
EV = re.compile(r'EV[TP]-[A-Z0-9]+-[A-Z0-9]+')
HORS = re.compile(r'exports-v11|audit-consequences|corrections-finales/|parcours/dossiers|observation-accords')
vus = set()


def remplacer(t, paires):
    for a, b in paires:
        for e in ENC:
            x, y = e(a), e(b)
            if x not in t:
                continue
            n = t.replace(y, '\0').replace(x, y).replace('\0', y)
            if n != t:
                t = n
                vus.add(a)
    return t


def etats(t):
    """Valeur « statut » / « statut_decrit » (texte affiché), seulement dans l'objet de l'événement visé."""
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
            if cle in ('"statut"', '"statut_decrit"'):
                chaines.append((m.start(), m.end(), list(pile)))
            cle = None
    for debut, fin, p in reversed(chaines):
        code = next((c[0] for c in reversed(p) if c[0]), None)
        for ev, fr, nfr, _, _ in D['etat']:
            if ev == code and t[debut + 1:fin - 1] == fr:
                t = t[:debut + 1] + nfr + t[fin - 1:]
                vus.add(ev)
    return t


fichiers = sorted(f for d in ('dist', 'referentiel', 'traduction') for f in glob.glob(d + '/**/*', recursive=True)
                  if f.endswith(('.html', '.json', '.js', '.csv')) and not HORS.search(f))
for f in fichiers:
    if f.endswith('.csv') and not re.search(r'/documents(_scenarios|_evenements)?\.csv$', f):
        continue
    t = n = lire(f)
    n = remplacer(n, D['documents'])
    if not f.endswith('.csv'):
        n = remplacer(n, D['affichage'])
    if f.endswith(('.json', '.js')):
        n = etats(n)
        for a, b, _ in D['cartes']:      # libellé de carte entier, entre guillemets
            for asc in (False, True):
                n = n.replace(json.dumps(a, ensure_ascii=asc), json.dumps(b, ensure_ascii=asc))
    if f.endswith('.html'):
        en = f == 'dist/en.html' or f.startswith('dist/en/')
        for ev, fr, nfr, a, b in D['etat']:
            if f.endswith('/evenements/%s.html' % ev.lower()):
                pre = '<dd>future · ' if en else '<dd>futur · '
                if pre + (a if en else fr) + '</dd>' in n:
                    n = n.replace(pre + (a if en else fr) + '</dd>', pre + (b if en else nfr) + '</dd>')
                    vus.add(ev)
        if en:
            for l in D['liens_en']:
                def ancre(m, l=l):
                    s = m[2]
                    for p in (l['auteur'], l['titre']):
                        if p:
                            for e in (html.escape, lambda v: html.escape(v, quote=False), lambda v: v):
                                if e(p[0]) + ' · ' in s:
                                    s = s.replace(e(p[0]) + ' · ', e(p[1]) + ' · ', 1)
                                    break
                    return m[1] + s + m[3]
                n = re.sub(r'(<a href="%s"[^>]*>)(.*?)(</a>)' % re.escape(html.escape(l['url'])), ancre, n)
    if n != t:
        if f.endswith('.json'):
            json.loads(n.lstrip('\ufeff'))
        ecrire(f, n)

p = 'traduction/memoire-en.json'
M = json.load(open(p, encoding='utf-8'))
neuf = {nfr: b for _, _, nfr, _, b in D['etat'] if M['fr_en'].get(nfr) != b}
neuf.update({fr: en for _, fr, en in D['cartes'] if M['fr_en'].get(fr) != en})
if neuf:
    M['fr_en'].update(neuf)
    json.dump(M, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

h = hashlib.sha256(open('dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
p = 'dist/data/evaluations.json'
ecrire(p, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(p)))
print('non trouvés (normal à un second passage) :',
      [a[:60] for a, _ in D['documents'] + D['affichage'] if a not in vus], [e[0] for e in D['etat'] if e[0] not in vus])
