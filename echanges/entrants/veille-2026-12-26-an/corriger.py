"""26/12/2026 (an) : phrases restées en français dans catalog-en traduites (et les mentions de date correspondantes
des pages anglaises). Valeurs entières seulement ; clés, titres et « content_fr » non touchés. Aucune probabilité,
estimation, seuil ni statut changé. Idempotent. Usage : python3 -I -B <ce fichier>
"""
import glob, html, json, os

ICI = os.path.dirname(os.path.abspath(__file__))
os.chdir(ICI + '/../../..')
tm = {x['fr']: x['en'] for x in json.load(open(ICI + '/donnees.json', encoding='utf-8'))['catalogue_en']}
lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)
GARDES = ('title', 'title_fr', 'reference_lead_original', 'by', 'content_fr', 'cap_document')

# 1. catalog-en : remplacement des seules valeurs, la mise en forme du fichier est conservée.
p = 'dist/data/catalog-en.json'
t = lire(p)
valeurs = set()


def releve(o, cle=None):
    if isinstance(o, dict):
        for k, v in o.items():
            releve(v, k)
    elif isinstance(o, list):
        for v in o:
            releve(v, cle)
    elif isinstance(o, str) and o in tm:
        assert cle not in GARDES or tm[o] == o, (cle, o)
        valeurs.add(o)


releve(json.loads(t.lstrip('\ufeff')))
for a in valeurs:
    for asc in (False, True):
        x = json.dumps(a, ensure_ascii=asc)
        # Une chaîne suivie de « : » est une clé : elle n'est jamais remplacée.
        morceaux = t.split(x)
        neuf = morceaux[0]
        for m in morceaux[1:]:
            neuf += (x if m.lstrip().startswith(':') else json.dumps(tm[a], ensure_ascii=asc)) + m
        t = neuf
json.loads(t.lstrip('\ufeff'))
ecrire(p, t)

# 2. Pages anglaises : mentions de date restées en français (les noms d'institutions des sources ne sont pas touchés).
MARQUES = ('(en ligne ;', '(numéro EconPol', '(événement)', '; mise à jour 2026-05-29', '(official drafting date) ;')
dates = [(a, b) for a, b in tm.items() if a != b and any(m in a for m in MARQUES)]
for f in glob.glob('dist/en/**/*.html', recursive=True):
    t = n = lire(f)
    for a, b in dates:
        for e in (lambda s: s, html.escape, lambda s: html.escape(s, quote=False)):
            n = n.replace(e(a), e(b))
    if n != t:
        ecrire(f, n)
        print(f)

# 3. Mémoire de traduction : les phrases nouvelles sont ajoutées, les existantes conservées.
p = 'traduction/memoire-en.json'
brut = lire(p)
M = json.loads(brut.lstrip('\ufeff'))
neuves = {a: b for a, b in tm.items() if a != b and a not in M['fr_en']}
if neuves:
    M['fr_en'].update(neuves)
    json.dump(M, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
