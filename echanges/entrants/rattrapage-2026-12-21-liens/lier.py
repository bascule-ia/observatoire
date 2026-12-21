"""Lot 3 du rattrapage du chemin complet (ordre choisi par Clément le 21/12/2026) : liens cliquables entre les fiches du référentiel.
Pour chaque fiche de scénario (FR et EN), ajoute dans « Les autres futurs sur ce sujet » des liens vers les scénarios à lire ensemble :
1) ceux que la fiche cite déjà en texte (et la réciproque), 2) les liens éditoriaux de editorial.py, 3) les scénarios qui partagent le plus
de cas d'usage dans les associations éditoriales de CAP (fusion/connections.py, recopiées dans CAS ci-dessous), 4) les scénarios des
dossiers du 12/12 qui s'y réfèrent. Les mentions « SC-xxx » du texte deviennent cliquables. Liens dans les deux sens, au plus 8 par fiche.
Un lien n'est ni une cause ni une probabilité jointe. Idempotent. Usage, depuis la racine : python3 -I echanges/entrants/rattrapage-2026-12-21-liens/lier.py"""
import collections, html, json, os, re, sys

sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from editorial import ED  # noqa: E402
R = os.path.abspath(os.path.join(ICI, '../../..')) + '/dist/'
MAX = 8
# Copie des listes CASES de CAP docs/pro/bascule-ia/fusion/connections.py (21/12/2026) : un cas d'usage = scénarios à lire ensemble.
CAS = [[1, 7, 16, 25, 68, 109, 138, 141, 142, 146], [20, 93, 107, 114, 115, 131, 133, 140], [11, 14, 105, 112, 117, 121, 123, 132], [8, 23, 118, 119], [8, 23, 107, 130],
       [20, 91, 92, 108, 115, 140, 143, 144], [8, 21, 111, 122], [20, 94, 108, 143, 144, 145], [8, 21, 122],
       [14, 72, 80, 102, 117, 123, 128, 141, 142], [102, 105, 112, 117, 121, 129, 132, 134, 137], [80, 112, 128, 141, 142], [23, 67, 130, 137],
       [16, 28, 29, 109, 110], [8, 24, 29, 110], [8, 29, 110], [8, 21, 117, 122],
       [28, 78, 113], [21, 78, 110, 113], [21, 78, 113, 122], [67, 75, 78, 113],
       [29, 58, 63, 65, 110], [8, 24, 29, 110], [8, 24, 29],
       [41, 42, 43, 44, 50, 55, 60, 139], [8, 43, 46, 50], [42, 43, 50, 83], [41, 42, 43, 48, 50, 141],
       [44, 46, 63, 65], [8, 46, 58, 88], [41, 46, 47, 50],
       [8, 75, 76, 130], [8, 23, 117, 122], [8, 75, 76, 128],
       [6, 21, 26, 27, 30, 66, 111, 146], [1, 6, 8, 10, 111, 126, 139, 146], [8, 26, 30, 126, 151],
       [30, 67, 69, 98, 104, 126, 130, 137], [8, 29, 30], [8, 67, 77, 130],
       [8, 21, 23, 112, 122], [8, 21, 117, 122], [8, 21, 122]]
DOSSIERS = {'scenarios-frontieres-2026-12-12.json': 'frontieres-technologiques', 'scenarios-opacite-humaine-2026-12-12.json': 'opacite-humaine'}
H2 = {False: 'Les autres futurs sur ce sujet</h2><div class="chips">', True: 'The other futures on this subject</h2><div class="chips">'}
e = lambda s: html.escape(s, quote=True)


def lire(p):
    return open(p, encoding='utf-8', newline='').read()


def ecrire(p, s):
    open(p, 'w', encoding='utf-8', newline='').write(s)


def main():
    pages = {f[:-5].upper() for f in os.listdir(R + 'scenarios') if re.match(r'sc-\d{3}\.html$', f)}
    actifs = {a['id']: a for a in json.load(open(R + 'data/scenarios-actifs.json', encoding='utf-8'))['active']}
    pages &= set(actifs)
    core = {x['id']: x for x in json.load(open(R + 'data/scenarios.json', encoding='utf-8'))['entries']}
    ref = sorted(s for s in pages if core.get(s, {}).get('author_type') != 'observatory_hypothesis')
    T = {False: {}, True: {}}
    for en in (False, True):
        for s in pages:
            p = R + ('en/' if en else '') + 'scenarios/%s.html' % s.lower()
            if os.path.exists(p):
                T[en][s] = html.unescape(re.search(r'<h1>(.*?)</h1>', lire(p), re.S).group(1)).strip()
    TR = json.load(open(R + '../echanges/entrants/rattrapage-2026-12-21-dossiers-en/traductions-en.json', encoding='utf-8'))
    dossier_rev = collections.defaultdict(list)
    for f, page in DOSSIERS.items():
        for x in json.load(open(R + 'data/' + f, encoding='utf-8'))['entries']:
            T[False][x['id']] = actifs[x['id']]['title']; T[True][x['id']] = TR.get(actifs[x['id']]['title'], actifs[x['id']]['title'])
            for r in x.get('related') or []:
                if r in pages:
                    dossier_rev[r].append((x['id'], '/sujets/%s#%s' % (page, x['id'])))
    co = collections.defaultdict(collections.Counter)
    for L in CAS:
        for a in L:
            for b in L:
                if a != b:
                    co['SC-%03d' % a]['SC-%03d' % b] += 1
    # Liens voulus (scénario → liste ordonnée), puis réciprocité
    voulu = collections.defaultdict(list)
    def ajoute(a, b):
        if a != b and b in pages and b not in voulu[a]:
            voulu[a].append(b)
    for s in ref:
        txt = re.sub(r'<a [^>]*>.*?</a>', '', lire(R + 'scenarios/%s.html' % s.lower()), flags=re.S)
        for c in sorted(set(re.findall(r'SC-\d{3}', txt))):
            ajoute(s, c); ajoute(c, s)
        for c in ED.get(s, []):
            ajoute(s, c); ajoute(c, s)
        for c, _ in sorted(co[s].items(), key=lambda kv: (-kv[1], kv[0]))[:3]:
            ajoute(s, c); ajoute(c, s)
    total = collections.Counter()
    for s in sorted(voulu):
        if s not in ref and core.get(s, {}).get('author_type') != 'observatory_hypothesis':
            continue
        cibles = voulu[s][:MAX] if s in ref else [c for c in voulu[s] if c in ref][:MAX]
        doss = dossier_rev.get(s, [])[:3] if s in ref else []
        for en in (False, True):
            p = R + ('en/' if en else '') + 'scenarios/%s.html' % s.lower()
            if not os.path.exists(p):
                continue
            h = lire(p); pref = '/en' if en else ''
            i = h.find(H2[en]); assert i >= 0, p
            fin = h.find('</div>', i); bloc = h[i + len(H2[en]):fin]
            neuf = ''
            for c in cibles:
                href = '%s/scenarios/%s' % (pref, c.lower())
                if 'href="%s"' % href not in bloc and 'href="%s"' % href not in neuf:
                    neuf += '<a href="%s">%s — %s</a>' % (href, c, e(T[en].get(c, c))); total['lien'] += 1
            for c, href in doss:
                href = pref + href
                if 'href="%s"' % href not in bloc and 'href="%s"' % href not in neuf:
                    neuf += '<a href="%s">%s — %s</a>' % (href, c, e(T[en].get(c, c))); total['dossier'] += 1
            # Mentions « SC-xxx » du texte rendues cliquables (dans <main>, hors liens, scripts et styles)
            h = h[:fin] + neuf + h[fin:]
            d, f = h.find('<main'), h.find('</main>')
            morceaux = re.split(r'(<a\b.*?</a>|<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', h[d:f], flags=re.S)
            for k, m in enumerate(morceaux):
                if m and not m.startswith('<'):
                    def lien(mm):
                        c = mm.group(0)
                        if c == s or c not in pages:
                            return c
                        total['mention'] += 1
                        return '<a href="%s/scenarios/%s">%s</a>' % (pref, c.lower(), c)
                    morceaux[k] = re.sub(r'(?<!ancien repère )(?<!former reference )\bSC-\d{3}\b', lien, m)
            h = h[:d] + ''.join(morceaux) + h[f:]
            ecrire(p, h)
    print(dict(total))


if __name__ == '__main__':
    main()
