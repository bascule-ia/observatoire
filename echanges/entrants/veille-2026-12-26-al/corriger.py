"""26/12/2026 (al) : erreurs de traduction FR/EN de la contre-relecture, textes restés en français dans catalog-en,
décimales à point des fiches d'événement françaises, numéro « ?v= » des données. Aucune probabilité, estimation,
seuil, rang ni état changé. Idempotent.
Usage : python3 -I -B <ce fichier>
"""
import glob, html, json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
os.chdir(ICI + '/../../..')
sys.path.insert(0, 'echanges/outils')
import traduire_en as T

D = json.load(open(ICI + '/donnees.json', encoding='utf-8'))
lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)


def modifier(f, fonction):
    t = lire(f)
    n = fonction(t)
    if n != t:
        ecrire(f, n)


def une(t, avant, apres):
    assert t.count(avant) == 1, avant
    return t.replace(avant, apres)


# 1. Mémoire de traduction.
p = 'traduction/memoire-en.json'
M = json.load(open(p, encoding='utf-8'))
for x in D['memoire_corrigee'] + D['memoire_ajouts']:
    M['fr_en'][x['fr']] = x['en']
json.dump(M, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
fr_en, rempl, motifs = T.charger()

# 2. Certitude : « aurait ajouté », « sans signe », « auraient déjà utilisé ».
for f in glob.glob('dist/en/**/*.html', recursive=True):
    def certitude(t):
        for a, b in D['pages_en']:
            t = t.replace(a, b)
        return t
    modifier(f, certitude)


def traduit(bloc, page):
    manquants = {}
    t = T.traduire_page(bloc, fr_en, rempl, motifs, manquants, page)
    assert not manquants, manquants
    return t.replace('href="/scenarios/', 'href="/en/scenarios/').replace('href="/sujets/', 'href="/en/sujets/')


# 3. SC-001 : réserve du 11/12 absente en anglais.
def sc001(t):
    if '/en/sujets/capacites#veille-capacites-fiabilite' in t:
        return t
    bloc = re.search(r'<p class="fnote">Veille du 11 décembre 2026 :.*?</p>', lire('dist/scenarios/sc-001.html'), re.S).group(0)
    titre = '<h2>Sources and attribution</h2>'
    return une(t, titre, titre + traduit(bloc, 'en/scenarios/sc-001.html'))


modifier('dist/en/scenarios/sc-001.html', sc001)


# 4. Sujet « capacités » : section de veille du 11/12 absente en anglais.
def capacites(t):
    if 'id="veille-capacites-fiabilite"' in t:
        return t
    fr = lire('dist/sujets/capacites.html')
    bloc = re.search(r'<section id="veille-capacites-fiabilite".*?</section>', fr, re.S).group(0)
    bloc = une(bloc, ', 10 décembre 2026, figure 4', ', 10 December 2026, figure 4')
    bloc = une(bloc, ', 9 décembre 2026, section 4.2, figure 25', ', 9 December 2026, section 4.2, figure 25')
    lien = traduit('<a href="#veille-capacites-fiabilite">Veille : capacités et fiabilité</a>', 'en/sujets/capacites.html')
    avant = '<a href="#choices">Prepare a choice</a></nav>'
    return une(t, avant, avant.replace('</nav>', lien + '</nav>') + traduit(bloc, 'en/sujets/capacites.html'))


modifier('dist/en/sujets/capacites.html', capacites)

# 5. Sélection : « 23 new futures ».
modifier('dist/en/selection.html', lambda t: t.replace('<h2>Interdisciplinary technology foresight</h2>',
                                                       '<h2>Interdisciplinary technology foresight: 23 new futures</h2>'))


# 6. SC-004 : la réserve (source du suivi absente des données) manquait en français.
def sc004(t):
    reserve = '<p class="fnote">Source du suivi non renseignée : appréciation à vérifier.</p>'
    if reserve in t:
        return t
    avant = 'lu dans la presse).</p></div><h3>Signaux à surveiller</h3>'
    return une(t, avant, avant.replace('</p></div>', '</p>' + reserve + '</div>'))


modifier('dist/scenarios/sc-004.html', sc004)


# 7. catalog-en.
def catalogue(t):
    for x in D['catalogue_en']:
        for asc in (False, True):
            a = json.dumps(x['fr'], ensure_ascii=asc)
            t = t.replace(a, json.dumps(x['en'], ensure_ascii=asc))
    json.loads(t.lstrip('\ufeff'))
    return t


modifier('dist/data/catalog-en.json', catalogue)


# 8. Fiches d'événement françaises : virgule décimale (le générateur est corrigé à part).
def virgules(t):
    return re.sub(r'<h3>Grandeurs de référence</h3><ul>.*?</ul>',
                  lambda m: re.sub(r'<b>(-?\d+)\.(\d+)</b>', r'<b>\1,\2</b>', m.group(0)), t, flags=re.S)


for f in glob.glob('dist/evenements/*.html'):
    modifier(f, virgules)

# 9. Les données changées par le lot du 26/12 prennent un nouveau numéro de cache.
for f in glob.glob('dist/**/*.html', recursive=True):
    modifier(f, lambda t: re.sub(r'((?:explorateur-horizontal|corrections-finales|fiches-consolidees|consequences-audit|atlas-v13)-data\.js)\?v=(?!20261226a)\w+',
                                 r'\1?v=20261226a', t))
