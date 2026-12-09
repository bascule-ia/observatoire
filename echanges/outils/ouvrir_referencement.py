"""Ouverture aux moteurs de recherche et aperçu des liens (go de Clément du 30 novembre 2026).

Dernière étape de la reconstruction, après harmoniser_rubriques.py. Rejouable :
- retire « noindex » de toutes les pages et pose une adresse canonique sur bascule-ia.org ;
- ajoute description, titre et image d'aperçu (Open Graph) sur l'accueil, les parcours et « Qui je suis » ;
- réécrit robots.txt (tout autorisé) et sitemap.xml (toutes les pages HTML) ;
- écrit les liens internes sans « .html » (7 décembre 2026) : Cloudflare redirige /page.html vers /page,
  et Google classait ces adresses en « Page avec redirection ».
"""
from pathlib import Path
from html import escape
import re

DIST = Path(__file__).resolve().parents[2] / 'dist'
SITE = 'https://bascule-ia.org'
# Nom daté : changer de nom force les messageries à reprendre l'image (refaite le 9/12 après la refonte du 1/12).
IMAGE = SITE + '/apercu-bascule-ia-2026-12-09.png'
# Cloudflare Pages sert /page.html à l'adresse /page : c'est cette adresse qui est canonique.
APERCUS = {
    'index.html': ('Bascule IA · Avant de décider, voyez ce que l’IA peut changer',
                   'Un outil gratuit et ouvert, sources à l’appui : pour chaque activité et chaque enjeu, les chemins possibles, leurs probabilités, leurs bénéfices et leurs risques, et les acteurs qui peuvent les orienter. Par Clément RICHIN.'),
    'parcours.html': ('Trois parcours guidés · Bascule IA',
                      'Emploi en France, pilotage d’entreprise, service public : trois exemples commentés, de la pratique jusqu’aux acteurs, avec leurs sources et leurs limites.'),
    'qui-je-suis.html': ('Clément RICHIN · à l’origine de Bascule IA',
                         'Pourquoi j’ai ouvert Bascule IA : poser sur la table ce que l’on sait, ce que l’on ignore et les choix qui restent ouverts face à l’IA.'),
}


def adresse(rel):
    if rel == 'index.html':
        return SITE + '/'
    if rel.endswith('/index.html'):
        return SITE + '/' + rel[:-len('index.html')]
    return SITE + '/' + rel[:-len('.html')]


LIEN = re.compile(r'''(href=)(["'])(?!(?:[a-z][a-z0-9+.-]*:(?!//bascule-ia\.org/))|//)([^"'#?]*?)((?:index)?\.html)([?#][^"']*)?\2''', re.I)


def sans_extension(m):
    chemin, fin, suite = m.group(3), m.group(4), m.group(5) or ''
    if fin.lower() == 'index.html':
        if chemin and not chemin.endswith('/'):
            return m.group(1) + m.group(2) + chemin + 'index' + suite + m.group(2)  # « monindex.html »
        chemin = chemin or './'
    return m.group(1) + m.group(2) + chemin + suite + m.group(2)


def ouvrir(path):
    rel = path.relative_to(DIST).as_posix()
    html = path.read_text(encoding='utf-8')
    if '</head>' not in html and '</title>' not in html:
        return None
    html = re.sub(r'\s*<meta name="robots" content="noindex[^"]*">', '', html)
    html = re.sub(r'<!-- BASCULE APERCU START -->.*?<!-- BASCULE APERCU END -->', '', html, flags=re.S)
    tete = '<link rel="canonical" href="' + adresse(rel) + '">'
    if rel in APERCUS:
        titre, desc = (escape(x, quote=True) for x in APERCUS[rel])
        html = re.sub(r'\s*<meta name="description"[^>]*>', '', html)
        tete += ('<meta name="description" content="' + desc + '">'
                 '<meta property="og:type" content="website"><meta property="og:site_name" content="Bascule IA">'
                 '<meta property="og:locale" content="fr_FR">'
                 '<meta property="og:title" content="' + titre + '"><meta property="og:description" content="' + desc + '">'
                 '<meta property="og:url" content="' + adresse(rel) + '"><meta property="og:image" content="' + IMAGE + '">'
                 '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
                 '<meta property="og:image:alt" content="Bascule IA, par Clément RICHIN : Avant de décider, voyez ce que l’IA peut changer.">'
                 '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="' + IMAGE + '">')
    bloc = '<!-- BASCULE APERCU START -->' + tete + '<!-- BASCULE APERCU END -->'
    # Certaines pages n'ont pas de </head> explicite : le bloc suit alors le titre.
    html = html.replace('</head>', bloc + '</head>', 1) if '</head>' in html else html.replace('</title>', '</title>' + bloc, 1)
    html = LIEN.sub(sans_extension, html)
    path.write_bytes(html.encode('utf-8'))
    return adresse(rel)


if __name__ == '__main__':
    pages = sorted(DIST.rglob('*.html'))
    adresses = [a for a in (ouvrir(p) for p in pages) if a]
    (DIST / 'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: ' + SITE + '/sitemap.xml\n', encoding='utf-8')
    plan = ''.join('<url><loc>' + escape(a) + '</loc></url>\n' for a in adresses)
    (DIST / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + plan + '</urlset>\n', encoding='utf-8')
    reste = sum('noindex' in p.read_text(encoding='utf-8') for p in pages)
    print(f'Référencement ouvert : {len(adresses)} pages dans le plan du site, {reste} page(s) encore en noindex.')
