"""31/12/2026 (éditions, vague l) : nouvelles éditions relues à la source, notées dans « limite » ; les valeurs affichées et les codes REF
ne changent pas. Deux libellés de cartes actualisés (prime d'activité, taux de marge) et libellés CSV de REF-PCV-08 alignés.
Aucune probabilité, estimation, seuil ni evenements.csv touché. Idempotent.
Usage : python3 -I -B <ce fichier>
"""
import csv, glob, html, io, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
os.chdir(ICI + '/../../../..')
D = json.load(open(ICI + '/donnees.json', encoding='utf-8'))
lire = lambda f: open(f, encoding='utf-8', newline='').read()
J = lambda s: json.dumps(s, ensure_ascii=False)


def ecrire(f, t):
    if t != lire(f):
        open(f, 'w', encoding='utf-8', newline='').write(t)
        print(f)


def noter(code, limite):
    note = D['textes'][D['notes'][code]][0]
    if note in limite:
        return limite
    if code == 'REF-PCV-08' and 'NACE Rev. 2.1' in limite:  # réserve déjà écrite
        note = D['textes']['ia'][0].replace(' Champ NACE Rev. 2.1, comparaison à lire avec prudence.', '')
        if note in limite:
            return limite
    l = limite.rstrip()
    return (l + ('' if not l or l.endswith('.') else '.') + ' ' + note).lstrip()


def lignes_csv(f):
    """Réécrit seulement les enregistrements modifiés ; les autres restent à l'octet près."""
    src = lire(f)
    eol = '\r\n' if '\r\n' in src else '\n'
    parts = src.splitlines(keepends=True)
    r = csv.reader(parts, delimiter=';')
    champs = [c.lstrip('\ufeff') for c in next(r)]
    out, fait = parts[:r.line_num], r.line_num
    for row in r:
        brut, fait = ''.join(parts[fait:r.line_num]), r.line_num
        d = dict(zip(champs, row))
        code = d.get('code')
        if code in D['notes']:
            n = dict(d, limite=noter(code, d['limite']))
            if 'libelle' in n:
                n['libelle'] = D['libelles'].get(code, {}).get(n['libelle'], n['libelle'])
            if n != d:
                o = io.StringIO(newline='')
                csv.writer(o, delimiter=';', lineterminator=eol).writerow([n[c] for c in champs])
                brut = o.getvalue()
        out.append(brut)
    ecrire(f, ''.join(out))


def objets(t):
    """Modifie limite et libellé dans les objets JSON qui portent un des codes, sans reformater le reste."""
    dec = json.JSONDecoder()
    codes = '|'.join(map(re.escape, D['notes']))
    for m in reversed(list(re.finditer(r'"(?:code|c)":\s?"(%s)"' % codes, t))):
        code, i = m[1], t.rfind('{', 0, m.start())
        n = dec.raw_decode(t[i:])[1]
        bloc = t[i:i + n]
        bloc = re.sub(r'("(?:limite|lim)":\s?)("(?:[^"\\]|\\.)*")', lambda g: g[1] + J(noter(code, json.loads(g[2]))), bloc)
        bloc = re.sub(r'("(?:libelle|l)":\s?)("(?:[^"\\]|\\.)*")',
                      lambda g: g[1] + J(D['libelles'].get(code, {}).get(json.loads(g[2]), json.loads(g[2]))), bloc)
        t = t[:i] + bloc + t[i + n:]
    return t


EXP = 'dist/exports-v13/'
lignes_csv(EXP + 'sources_references.csv')
lignes_csv(EXP + 'evenement_sources.csv')

for f in [EXP + 'observatoire.json', 'dist/corrections-finales-data.js', *glob.glob('dist/atlas-v1*-data.js'),
          *glob.glob('dist/explorateur-horizontal-data*.js*'), *glob.glob('variantes/claude-2026-11-29/donnees.js*')]:
    ecrire(f, objets(lire(f)))

p = 'traduction/memoire-en.json'
brut = lire(p)
mem = json.loads(brut)
neuf = {a: b for a, b in D['textes'].values() if mem['fr_en'].get(a) != b}
if neuf:
    mem['fr_en'].update(neuf)
    ecrire(p, json.dumps(mem, ensure_ascii=False, indent=1) + ('\n' if brut.endswith('\n') else ''))
