"""En-tête et charte communs, sans changement du corpus ou des interactions."""
from pathlib import Path
import re
import os

ROOT = Path(__file__).resolve().parents[2] / 'dist'
# Décision de Clément du 29 novembre : Explorer et Parcours guidés ne font qu'une rubrique,
# et l'auteur est identifié tout de suite, en signature près du logo.
MENU = [('index.html', 'Explorer'), ('demarche.html', 'La démarche'),
        ('bibliotheque.html', 'Bibliothèque'), ('qui-je-suis.html', 'Qui je suis')]
AUTEUR = 'Clément RICHIN'
# L'ancien accueil (arbre en six colonnes) est gardé sous ce nom depuis le 1er décembre 2026.
EXPLORATEUR = 'arbre.html'
PARCOURS = '<p class="bascule-parcours" id="parcours-guides">Ou suivre un <a href="parcours.html">parcours guidé</a> : trois exemples commentés, de la pratique jusqu’aux acteurs.</p>'
PERSONNE = '<script type="application/ld+json" data-bascule-auteur>{"@context":"https://schema.org","@type":"Person","name":"Clément Richin","image":"https://bascule-ia.org/clement-richin.jpg","jobTitle":"Expert en IA, COO","description":"Ingénieur généraliste spécialisé en logistique, expert en IA et COO, à l’origine de l’observatoire Bascule IA.","homeLocation":{"@type":"Place","name":"Bordeaux"},"knowsAbout":["Intelligence artificielle","Impacts de l’IA","Logistique","Opérations"]}</script>'

# Décision de Clément du 30 novembre : MIT pour le code, CC BY 4.0 pour les textes et les données,
# signalés en pied de chaque page et expliqués sur la page « La démarche ».
PIED = '<!-- BASCULE PIED START --><footer class="bascule-pied"><p>Textes et données : <a href="https://creativecommons.org/licenses/by/4.0/deed.fr" rel="license">CC BY 4.0</a> · Code : MIT · par <a href="{p}qui-je-suis.html">Clément RICHIN</a> · <a href="{p}demarche.html#licence">Licence et réutilisation</a></p></footer><!-- BASCULE PIED END -->'
LICENCE = '<section class="home-why" id="licence" aria-labelledby="licence-title"><p class="eyebrow">Licence et réutilisation</p><h2 id="licence-title">Reprendre, adapter, partager.</h2><p>Les textes, analyses et données originales de Bascule IA sont sous licence <a href="https://creativecommons.org/licenses/by/4.0/deed.fr" rel="license">Creative Commons Attribution 4.0 (CC BY 4.0)</a>. Vous pouvez les reprendre, les adapter et les partager, y compris à des fins commerciales, en citant « Bascule IA, par Clément RICHIN », avec un lien vers la source et en indiquant vos modifications.</p><p>Le code du site est sous licence MIT : il peut être réutilisé et modifié librement, en conservant la mention de licence.</p><p>Les études, données et documents de tiers cités gardent leurs propres conditions de réutilisation ; ces licences ne s’y étendent pas.</p></section>'

IDENT = re.compile(r'^(?:[A-Za-z0-9]+(?:[-:][A-Za-z0-9_-]+)+|E\d+)$')

def titres_evenements():
    """Titres lisibles des événements, pour remplacer les codes internes dans la page Parcours."""
    import json
    titres = {}
    ob = json.loads((ROOT / 'exports-v13' / 'observatoire.json').read_text(encoding='utf-8'))
    evs = ob['evenements'] if isinstance(ob['evenements'], list) else list(ob['evenements'].values())
    for e in evs:
        if e.get('id') and e.get('titre'):
            titres[e['id']] = e['titre']
    s = (ROOT / 'corrections-finales-data.js').read_text(encoding='utf-8')
    titres.update(json.loads(s[s.index('{'):s.rindex('}') + 1]).get('titres', {}))
    return titres

def sans_codes_internes(html):
    """Décision de Clément du 29 novembre : aucun code interne ni curseur visible dans les parcours."""
    titres = titres_evenements()
    for m in re.finditer(r'<div class="card[^"]*" data-g="([^"]+)"[^>]*><b>(.*?)</b>', html):
        titres.setdefault(m[1], re.sub(r'<[^>]+>', '', m[2]))
    cartes = {}
    for m in re.finditer(r'<div class=[\'"]card ([^\'"]*)[\'"] data-g=[\'"]([^\'"]+)[\'"][^>]*><b>(.*?)</b>', html):
        if m[1].split()[0] in ('act', 'nr'):
            continue  # cartes d'acteurs : leur titre est un rôle, pas l'étape du parcours
        m = (None, None, m[2], m[3])
        for jeton in m[2].split():
            cartes.setdefault(jeton.split(':')[0], re.sub(r'<[^>]+>', '', m[3]))
    def intervient(m):
        noms = [cartes.get(c.strip()) for c in m[1].split(',')]
        noms = [n for n in dict.fromkeys(noms) if n]
        return '<span class=s>— intervient sur : ' + ' ; '.join(noms) + '</span>' if noms else ''
    html = re.sub(r'<span class=s>— intervient en : ([^<]+)</span>', intervient, html)
    html = re.sub(r' — voir (E\d+)', lambda m: f'<span class=s data-ref="{m[1]}" hidden></span>', html)
    def lien(m):
        mot, code = m[1], m[2]
        if code in titres:
            return f'{mot} « {titres[code]} »'
        return '' if IDENT.match(code) else f'{mot} {code}'
    html = re.sub(r'(vers|depuis) <code>([^<]*)</code>( —)?', lambda m: (lambda r: r + (m[3] or '') if r else '')(lien(m)), html)
    html = re.sub(r'Indicateur associé <code>([^<]*)</code>', lambda m: 'Indicateur associé' + (f' « {titres[m[1]]} »' if m[1] in titres else ''), html)
    html = re.sub(r'<code>([^<]*)</code> ?', lambda m: '' if IDENT.match(m[1]) else m[1] + ' ', html)
    # Les renvois de source restent lisibles par programme, sans s'afficher.
    html = re.sub(r'<span class=s>\[([^\]<]+)\]</span>', lambda m: f'<span class=s data-ref="{m[1]}" hidden></span>', html)
    html = re.sub(r'(?<=[\s(])((?:EVT|EVP)-[A-Z0-9]+(?:-[A-Z0-9]+)*)(?=[\s.,;:)])', lambda m: f'« {titres[m[1]]} »' if m[1] in titres else m[1], html)
    IDS = r'(?:PUB|PREC|REF|EVT|EVP|E)[-A-Z0-9]*\d[-A-Z0-9]*'
    html = re.sub(r' \((' + IDS + r'(?:[,;] ' + IDS + r')*)\)', lambda m: f'<span class=s data-ref="{m[1]}" hidden></span>', html)
    # Le curseur « Position » doublait les boutons de colonnes : il n'est plus affiché.
    html = html.replace("const label=document.createElement('label');label.append('Position ',range);nav.append(label,state);", 'nav.append(state);')
    return html

def harmoniser(path):
    html = path.read_text(encoding='utf-8')
    if not re.search(r'<body\b', html, re.I):
        return
    if re.search(r'<html[^>]*lang=[\"\x27]?en', html, re.I):
        return
    rel = path.relative_to(ROOT).as_posix()
    # Accueil « une ligne » du 1er décembre 2026 : page autonome, avec son propre en-tête et son pied.
    if 'data-bascule-autonome' in html:
        return
    html=html.replace('Clément Richin','Clément RICHIN')
    prefix = os.path.relpath(ROOT, path.parent).replace('\\', '/')
    prefix = '' if prefix == '.' else prefix + '/'
    html = re.sub(r'<!-- BASCULE NAV START -->.*?<!-- BASCULE NAV END -->', '', html, flags=re.S)
    html = re.sub(r'<link[^>]*data-bascule-charte[^>]*>', '', html)
    if rel == EXPLORATEUR:
        html = re.sub(r'<nav class="nav" aria-label="Navigation principale">.*?</nav>', '', html, flags=re.S)
        html = html.replace('\n  \n', '\n\n')
    if rel == 'exploration-detaillee.html':
        html = re.sub(r'<header class="masthead">.*?</header>', '', html, count=1, flags=re.S)
    if rel == 'bibliotheque.html':
        html = re.sub(r'<div class="demo">.*?</div>', '', html, count=1, flags=re.S)
        html = re.sub(r'<header>.*?</header>', '', html, count=1, flags=re.S)
        html = re.sub(r'<h1>.*?</h1>', '<h1>La bibliothèque de Bascule IA</h1>', html, count=1, flags=re.S)
        if 'id="bibliotheque-entree"' not in html:
            html = re.sub(r'<section class="hero">.*?</section>', '<section class="bascule-intro" id="bibliotheque-entree"><p class="eyebrow">Retrouver les sources et approfondir</p><h1>La bibliothèque de Bascule IA</h1><p>Retrouvez les observations, les scénarios et les études qui éclairent les chemins possibles. Chaque ressource garde sa date, son contexte et ses limites.</p><div class="bascule-raccourcis"><a href="#subjects">Les dossiers par sujet</a><a href="#sources">Les sources</a><a href="selection.html">Le référentiel des scénarios</a><a href="consequences-documentees.html">Les conséquences documentées</a></div></section>', html, count=1, flags=re.S)
    if rel == 'parcours.html':
        html = sans_codes_internes(html)
        html = html.replace('Bascule IA — trois parcours exemplaires', 'Trois parcours pour relier les effets de l’IA')
        html = re.sub(r'<aside class="review-banner">(.*?)</aside>', r'<details class="bascule-relecture"><summary>Relecture, sources et limites de ce parcours</summary>\1</details>', html, flags=re.S)
    # Les anciens raccourcis globaux font double emploi avec le menu conservé.
    html = re.sub(r'<nav class="author-nav"[^>]*>.*?</nav>', '', html, flags=re.S)
    html = html.replace('href="/#subjects"', 'href="/index.html"')
    active = rel if rel in dict(MENU) else ('index.html' if rel in ('parcours.html',) or rel in ('emploi-choix.html', 'accords-ia.html') else 'bibliotheque.html' if rel.startswith(('analyses/', 'scenarios/')) or rel == 'selection.html' else 'index.html')
    links = ''.join('<li><a href="'+prefix+url+'"'+(' aria-current="page"' if active == url else '')+'>'+label+'</a></li>' for url,label in MENU)
    nav = '<!-- BASCULE NAV START --><header class="bascule-header"><nav class="bascule-nav" aria-label="Navigation principale"><a class="bascule-logo" href="'+prefix+'index.html">Bascule<b>IA</b></a><a class="bascule-auteur" href="'+prefix+'qui-je-suis.html">par '+AUTEUR+'</a><ul>'+links+'</ul></nav></header><!-- BASCULE NAV END -->'
    html = re.sub(r'(<body\b[^>]*>)', lambda m:m[0]+nav, html, count=1)
    css = '<link data-bascule-charte rel="stylesheet" href="'+prefix+'bascule-charte.css">'
    # Le lien vient après les feuilles existantes pour assurer une charte unique.
    body = re.search(r'<body\b[^>]*>', html)
    pos = html.find('</head>')
    if pos >= 0:
        html = html[:pos]+css+html[pos:]
    else:
        html = html[:body.start()]+css+html[body.start():]
    if rel == EXPLORATEUR:
        html = re.sub(r'\n<p class="bascule-parcours"[^>]*>.*?</p>', '', html, flags=re.S)
        # Le lien vers les parcours guidés suit l'encadré de choix (étapes 0, 1, 2) depuis le 30/11.
        if '<!-- BASCULE CHOIX FIN -->' in html:
            html = html.replace('<!-- BASCULE CHOIX FIN -->', '<!-- BASCULE CHOIX FIN -->\n'+PARCOURS, 1)
        else:
            html = html.replace('</button>\n  </div>\n\n  <div class="picker"', '</button>\n  </div>\n'+PARCOURS+'\n\n  <div class="picker"', 1)
    if rel == 'qui-je-suis.html':
        html = re.sub(r'<script type="application/ld\+json" data-bascule-auteur>.*?</script>', '', html, flags=re.S)
        html = re.sub(r'<title>.*?</title>', '<title>Clément RICHIN · expert en IA, à l’origine de Bascule IA</title>', html, count=1, flags=re.S)
        html = html.replace('</head>', PERSONNE+'</head>', 1)
    if rel == EXPLORATEUR:
        # La feuille de la variante se trouve après body : répéter la priorité à sa fin.
        html = html.replace('</style>\n\n<div class="wrap">', '</style>'+css+'\n\n<div class="wrap">')
    html = re.sub(r'<!-- BASCULE PIED START -->.*?<!-- BASCULE PIED END -->', '', html, flags=re.S)
    fin = html.rfind('</body>')
    pied = PIED.replace('{p}', prefix)
    html = html[:fin]+pied+html[fin:] if fin >= 0 else html+pied
    if rel == 'demarche.html' and 'id="licence"' not in html:
        html = html.replace('</main>', LICENCE+'</main>', 1)
    html = re.sub(r'<body([^>]*)>', lambda m:'<body'+m[1]+' data-bascule-page="'+('explorer' if rel == EXPLORATEUR else 'document')+'">' if 'data-bascule-page=' not in m[1] else m[0], html, count=1)
    path.write_bytes(html.encode('utf-8'))

if __name__ == '__main__':
    pages = list(ROOT.rglob('*.html'))
    for p in pages:
        harmoniser(p)
    print(f'Charte appliquée aux pages françaises parmi {len(pages)} pages ; données inchangées.')
