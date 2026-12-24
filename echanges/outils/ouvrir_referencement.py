"""Ouverture aux moteurs de recherche et aperçu des liens (go de Clément du 30 novembre 2026).

Dernière étape de la reconstruction, après harmoniser_rubriques.py. Rejouable :
- retire « noindex » de toutes les pages et pose une adresse canonique sur bascule-ia.org ;
- ajoute sur toutes les pages, FR et EN, description, titre et image de partage (Open Graph), et l'adresse du flux Atom ;
  l'image est la plus récente de dist/partage/ : celle du dossier ou de l'article si elle existe, sinon celle du site
  (images produites par echanges/outils/apercu/generer.cjs) ;
- pose le balisage schema.org : WebSite sur l'accueil, Dataset (avec les téléchargements) sur /evenements/ ;
- réécrit robots.txt (tout autorisé) et sitemap.xml (toutes les pages HTML, dates « lastmod » conservées) ;
- écrit les liens internes sans « .html » (7 décembre 2026) : Cloudflare redirige /page.html vers /page,
  et Google classait ces adresses en « Page avec redirection ».
"""
from pathlib import Path
from html import escape, unescape
import json
import re

DIST = Path(__file__).resolve().parents[2] / 'dist'
SITE = 'https://bascule-ia.org'
PARTAGE = DIST / 'partage'
# Produite et décrite par echanges/outils/preparer-audience.cjs, hors du plan du site.
EXCLUES = {'confidentialite.html'}
# Cloudflare Pages sert /page.html à l'adresse /page : c'est cette adresse qui est canonique.
APERCUS = {
    'index.html': ('Bascule IA · Avant de décider, voyez ce que l’IA peut changer',
                   'Un outil gratuit et ouvert, sources à l’appui : pour chaque activité et chaque enjeu, les chemins possibles, leurs probabilités, leurs bénéfices et leurs risques, et les acteurs qui peuvent les orienter. Par Clément RICHIN.'),
    'parcours.html': ('Trois parcours guidés · Bascule IA',
                      'Emploi en France, pilotage d’entreprise, service public : trois exemples commentés, de la pratique jusqu’aux acteurs, avec leurs sources et leurs limites.'),
    'qui-je-suis.html': ('Clément RICHIN · à l’origine de Bascule IA',
                         'Pourquoi j’ai ouvert Bascule IA : poser sur la table ce que l’on sait, ce que l’on ignore et les choix qui restent ouverts face à l’IA.'),
    'en.html': ('Bascule IA · Before deciding, see what AI can change',
                'A free and open tool, with sources: for each activity and each issue, the possible pathways, their probabilities, their benefits and risks, and the actors who can steer them. By Clément RICHIN.'),
    'en/about.html': ('Clément RICHIN · founder of Bascule IA',
                      'Why I opened Bascule IA: to put on the table what we know, what we do not know and the choices that remain open in the face of AI.'),
    'accords-ia.html': (None, 'Que promettent les accords d’entreprise sur l’IA ? Un décompte des engagements écrits dans les textes publiés, avec la méthode, les sources et les limites.'),
    'en/accords-ia.html': (None, 'What do company agreements promise about AI? A count of the written commitments in published texts, with the method, sources and limits.'),
    'consequences-documentees.html': (None, 'Que mesurent vraiment les chiffres ? Les effets possibles de l’IA, les personnes concernées et ce que les données permettent réellement de mesurer.'),
    'en/consequences-documentees.html': (None, 'What do the figures really measure? The possible effects of AI, the people concerned and what the data can actually measure.'),
    'emploi-choix.html': (None, 'L’IA permet de produire autant avec moins de travail humain : que fait-on du temps et des gains libérés ? Les chemins possibles et qui peut agir.'),
    'en/employment-choices.html': (None, 'AI makes it possible to produce as much with less human work: what do we do with the time and gains freed up? The possible pathways and who can act.'),
    'arbre.html': (None, 'L’arbre de Bascule IA, étape par étape : pour chaque activité et chaque enjeu, les chemins possibles, leurs probabilités, leurs bénéfices et leurs risques, et qui peut agir.'),
}
# Titre et description alignés sur les recherches relevées le 23/12/2026 (FR et EN) ; le titre affiché dans la page ne change pas.
TITRES = json.loads((Path(__file__).parent / 'titres_recherche.json').read_text(encoding='utf-8'))
# Description commune à près de 400 pages : on la remplace par une description propre à la page.
GENERIQUES = ('Pratiques, transformations et conséquences de l’IA : analyses sourcées par Clément RICHIN.',
              'Practices, transformations and consequences of AI: sourced analyses by Clément RICHIN.')
CREATEUR = {'@type': 'Person', 'name': 'Clément RICHIN', 'url': SITE + '/qui-je-suis', 'sameAs': 'https://www.linkedin.com/in/crichin'}
DOI = 'https://doi.org/10.5281/zenodo.24751081'
LICENCE = 'https://creativecommons.org/licenses/by/4.0/'
TABLES = [('observatoire.json', 'Référence complète (JSON)', 'Full reference (JSON)'),
          ('evenements.csv', 'Événements', 'Events'), ('consequences.csv', 'Conséquences', 'Consequences'),
          ('acteurs.csv', 'Acteurs', 'Actors'), ('estimations_historique.csv', 'Historique des estimations', 'History of estimates'),
          ('sources_references.csv', 'Sources', 'Sources'), ('DICTIONNAIRE-DES-CHAMPS.csv', 'Dictionnaire des champs', 'Field dictionary')]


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


def texte(html):
    return re.sub(r'\s+', ' ', unescape(re.sub(r'<[^>]+>', ' ', html))).strip()


def script_ld(donnees):
    return '<script type="application/ld+json">' + json.dumps(donnees, ensure_ascii=False).replace('<', '\\u003c') + '</script>'


def decrire(html, en):
    """Description propre à la page : titre et mécanisme pour un scénario, titre et contenu type pour les autres."""
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', html, re.S)
    titre = texte(h1[1]) if h1 else texte(re.search(r'<title>(.*?)</title>', html, re.S)[1]).split(' · ')[0]
    m = re.search(r'<h3>(?:Mécanisme et conditions|Mechanism and conditions)</h3><p>(.*?)</p>', html, re.S)
    lien = ': ' if en else ' : '
    if titre[-1] in '?!.':
        lien = ' '
    if m:
        return titre + lien + texte(m[1])
    return titre + lien + ('observations, effects, possible futures and choices, with their sources.' if en
                           else 'observations, effets, futurs possibles et choix, avec leurs sources.').replace('obs', 'Obs' if lien == ' ' else 'obs', 1)


def image(rel, en):
    """Image de partage la plus récente : propre au dossier ou à l'article, sinon celle du site."""
    langue = 'en' if en else 'fr'
    court = rel.removeprefix('en/').removesuffix('.html').replace('/', '-')
    propres = sorted(PARTAGE.glob(court + '-' + langue + '-20??-??-??.png'))
    choix = propres or sorted(PARTAGE.glob('bascule-ia-' + langue + '-20??-??-??.png'))
    return SITE + '/partage/' + choix[-1].name, bool(propres)


def date_donnees():
    return re.search(r'"asof":"(\d{4}-\d\d-\d\d)"', (DIST / 'accueil-vivant-data.js').read_text(encoding='utf-8'))[1]


def jeu_de_donnees(en):
    """Balisage Dataset (Google Dataset Search) : https://developers.google.com/search/docs/appearance/structured-data/dataset"""
    return script_ld({
        '@context': 'https://schema.org', '@type': 'Dataset',
        'name': 'Bascule IA: observatory of the impacts of AI' if en else 'Bascule IA : observatoire des impacts de l’IA',
        'alternateName': ['Bascule IA', 'Bascule IA — Observatoire des impacts de l\'IA'],
        'description': (
            'Free public dataset on the possible impacts of artificial intelligence, with sources. It describes 216 dated and verifiable events (threshold, population, deadline), their estimated probability, their favourable and unfavourable consequences, the people concerned, the actors who can steer them, and more than 2,000 references. Probabilities are the judgement of a single estimator, Claude (an AI model), not calibrated forecasts. What is not measured is stated as such. Field names and texts are in French; the display layer also exists in English.'
            if en else
            'Jeu de données public et gratuit sur les impacts possibles de l’intelligence artificielle, sources à l’appui. Il décrit 216 événements datés et vérifiables (seuil, population, échéance), leur probabilité estimée, leurs conséquences favorables et défavorables, les personnes concernées, les acteurs qui peuvent les orienter et plus de 2 000 références. Les probabilités sont le jugement d’un seul estimateur, Claude (un modèle d’IA), pas des prévisions calibrées. Ce qui n’est pas mesuré est indiqué comme tel.'),
        'url': SITE + ('/en' if en else '') + '/evenements/',
        'sameAs': 'https://huggingface.co/datasets/bascule-ia/observatoire',
        'identifier': DOI,
        'license': LICENCE,
        'isAccessibleForFree': True,
        'inLanguage': ['fr', 'en'],
        'dateModified': date_donnees(),
        'creator': CREATEUR,
        'keywords': ['artificial intelligence', 'impacts of AI', 'employment', 'public policy', 'foresight'] if en
        else ['intelligence artificielle', 'impacts de l’IA', 'emploi', 'politiques publiques', 'prospective'],
        'measurementTechnique': SITE + '/exports-v13/02-METHODE-D-ESTIMATION.md',
        'variableMeasured': 'Estimated probability of each event (%)' if en else 'Probabilité estimée de chaque événement (%)',
        'distribution': [{'@type': 'DataDownload', 'name': (ten if en else tfr),
                          'encodingFormat': 'application/json' if f.endswith('json') else 'text/csv',
                          'contentUrl': SITE + '/exports-v13/' + f} for f, tfr, ten in TABLES]
        + [{'@type': 'DataDownload', 'name': 'English display layer (JSON)' if en else 'Couche affichée en anglais (JSON)',
            'inLanguage': 'en', 'encodingFormat': 'application/json', 'contentUrl': SITE + '/explorateur-horizontal-data-en.json'}],
    })


def telechargements(en):
    """Le balisage Dataset doit décrire ce que la page montre : les fichiers, la licence et la référence à citer."""
    liens = ' · '.join(f'<a href="/exports-v13/{f}">{ten if en else tfr}</a>' for f, tfr, ten in TABLES)
    if en:
        titre, suite = 'Download the data', f'JSON and CSV files (separator “;”, texts in French), under licence <a href="{LICENCE}" rel="license">CC BY 4.0</a>. To cite: Bascule IA, by Clément RICHIN, <a href="{DOI}">DOI 10.5281/zenodo.24751081</a>.'
    else:
        titre, suite = 'Télécharger les données', f'Fichiers JSON et CSV (séparateur « ; »), sous licence <a href="{LICENCE}deed.fr" rel="license">CC BY 4.0</a>. Pour citer : Bascule IA, par Clément RICHIN, <a href="{DOI}">DOI 10.5281/zenodo.24751081</a>.'
    return f'<!-- BASCULE DONNEES START --><section id="donnees"><h2>{titre}</h2><p>{suite}</p><p>{liens}</p></section><!-- BASCULE DONNEES END -->'


def ouvrir(path):
    rel = path.relative_to(DIST).as_posix()
    html = path.read_bytes().decode('utf-8')
    if rel in EXCLUES or ('</head>' not in html and '</title>' not in html):
        return None
    en = bool(re.search(r'<html\b[^>]*\blang="en', html[:400]))
    avant = re.search(r'<meta name="description" content="([^"]*)">', html)  # parfois dans l'ancien bloc APERCU, retiré ci-dessous
    html = re.sub(r'\s*<meta name="robots" content="noindex[^"]*">', '', html)
    html = re.sub(r'<!-- BASCULE APERCU START -->.*?<!-- BASCULE APERCU END -->', '', html, flags=re.S)
    html = re.sub(r'<!-- BASCULE DONNEES START -->.*?<!-- BASCULE DONNEES END -->', '', html, flags=re.S)
    # Le bloc ci-dessous est le seul à porter ces balises.
    html = re.sub(r'<link rel="canonical"[^>]*>|<meta (?:property="og:|name="twitter:)[^>]*>', '', html)
    titre, desc = TITRES.get(rel) or APERCUS.get(rel, (None, None))
    if rel in TITRES:
        html = re.sub(r'<title>.*?</title>', lambda _: '<title>' + escape(titre, quote=False) + '</title>', html, count=1, flags=re.S)
    titre = titre or texte(re.search(r'<title>(.*?)</title>', html, re.S)[1])
    m = re.search(r'<meta name="description" content="([^"]*)">', html)
    ancienne = unescape(avant[1]) if avant else ''
    if not desc:
        desc = decrire(html, en) if ancienne in GENERIQUES else ancienne
    if not desc:
        raise SystemExit(rel + ' : page sans description, à ajouter dans APERCUS.')
    e = lambda x: escape(x, quote=True)
    if desc != ancienne or not m:
        balise = '<meta name="description" content="' + e(desc) + '">'
        html = html.replace(m[0], balise, 1) if m else html.replace('<title>', balise + '<title>', 1)
    img, propre = image(rel, en)
    phrase = 'Before deciding, see what AI can change.' if en else 'Avant de décider, voyez ce que l’IA peut changer.'
    if propre:
        phrase = texte(re.search(r'<h1[^>]*>(.*?)</h1>', html, re.S)[1])
    alt = ('Bascule IA, by Clément RICHIN: ' if en else 'Bascule IA, par Clément RICHIN : ') + phrase
    alt += ' Below, a cloud of dots: each event of the observatory, from unlikely to very likely.' if en else ' En dessous, un nuage de points : les événements de l’observatoire, du peu probable au très probable.'
    article = re.match(r'(?:en/)?(?:evenements|scenarios|sujets|enquetes|articles)/(?!index\.html)', rel)
    tete = ('<link rel="canonical" href="' + adresse(rel) + '">'
            '<meta property="og:type" content="' + ('article' if article else 'website') + '"><meta property="og:site_name" content="Bascule IA">'
            '<meta property="og:locale" content="' + ('en_GB' if en else 'fr_FR') + '">'
            '<meta property="og:title" content="' + e(titre) + '"><meta property="og:description" content="' + e(desc) + '">'
            '<meta property="og:url" content="' + adresse(rel) + '"><meta property="og:image" content="' + img + '">'
            '<meta property="og:image:type" content="image/png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            '<meta property="og:image:alt" content="' + e(alt) + '">'
            '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="' + img + '"><meta name="twitter:image:alt" content="' + e(alt) + '">')
    if (DIST / 'flux.xml').exists():  # flux Atom, s'il est produit
        tete += ('<link rel="alternate" type="application/atom+xml" title="' + ('Bascule IA: updates' if en else 'Bascule IA : mises à jour') + '" href="' + ('/en' if en else '') + '/flux.xml">')
    if rel == 'index.html':
        tete += script_ld({'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Bascule IA', 'alternateName': 'bascule-ia.org',
                           'url': SITE + '/', 'inLanguage': ['fr', 'en'], 'description': desc, 'license': LICENCE, 'creator': CREATEUR, 'publisher': CREATEUR})
    if rel in ('evenements/index.html', 'en/evenements/index.html'):
        tete += jeu_de_donnees(en)
        html = html.replace('</main>', telechargements(en) + '</main>', 1)
    bloc = '<!-- BASCULE APERCU START -->' + tete + '<!-- BASCULE APERCU END -->'
    # Certaines pages n'ont pas de </head> explicite : le bloc suit alors le titre.
    html = html.replace('</head>', bloc + '</head>', 1) if '</head>' in html else html.replace('</title>', '</title>' + bloc, 1)
    html = LIEN.sub(sans_extension, html)
    if html.encode('utf-8') != path.read_bytes():
        path.write_bytes(html.encode('utf-8'))
    return adresse(rel)


def plan(adresses, dates=None):
    """sitemap.xml : garde l'ordre et les dates déjà écrits, retire les pages disparues, ajoute les nouvelles à la fin."""
    f = DIST / 'sitemap.xml'
    dates, voulues = dict(dates or {}), dict.fromkeys(adresses)
    lignes = []
    for ligne in (f.read_text(encoding='utf-8').splitlines() if f.exists() else []):
        m = re.search(r'<loc>([^<]+)</loc>', ligne)
        a = m and unescape(m[1])
        if a not in voulues:
            continue
        del voulues[a]
        if a in dates:
            ligne = re.sub(r'(?:<lastmod>[^<]*</lastmod>)?</url>', '<lastmod>' + dates[a] + '</lastmod></url>', ligne)
        lignes.append(ligne)
    lignes += ['<url><loc>' + escape(a) + '</loc>' + ('<lastmod>' + dates[a] + '</lastmod>' if a in dates else '') + '</url>' for a in voulues]
    f.write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(lignes) + '\n</urlset>\n', encoding='utf-8')


def tout_ouvrir(dates=None):
    pages = sorted(DIST.rglob('*.html'))
    adresses = [a for a in (ouvrir(p) for p in pages) if a]
    plan(adresses, dates)
    return pages, adresses


if __name__ == '__main__':
    pages, adresses = tout_ouvrir()
    (DIST / 'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: ' + SITE + '/sitemap.xml\n', encoding='utf-8')
    reste = sum('noindex' in p.read_text(encoding='utf-8') for p in pages)
    print(f'Référencement ouvert : {len(adresses)} pages dans le plan du site, {reste} page(s) encore en noindex.')
