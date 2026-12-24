#!/usr/bin/env python3
"""Pages d'articles : dist/articles/<slug>.html (français), dist/en/articles/<slug>.html (anglais) et leurs listes.

Usage, depuis la racine du dépôt :
  python3 -B echanges/outils/construire_articles.py <dossier>          # lit <slug>.fr.md et <slug>.en.md
  node echanges/outils/apercu/generer.cjs                              # image de partage au titre de l'article (facultatif)
  python3 -B echanges/outils/ouvrir_referencement.py                   # seulement si une image vient d'être produite
  python3 -B echanges/outils/construire_articles.py --retirer <slug>   # retire l'article dans les deux langues

En-tête de chaque fichier, entre deux lignes « --- » (YAML simple : une clé par ligne, listes en « - ») :
  title, description, slug, date (AAAA-MM-JJ)   obligatoires
  updated (AAAA-MM-JJ)                          si l'article a été repris
  sources   liste : une URL, un lien [titre](URL), un texte, ou « titre: / url: / date: / note: »
  fiches    liste : SC-184, EVT-EMP-T1 ou une adresse du site (/sujets/sante), affichées avec leur titre

Le corps est en markdown courant : titres, paragraphes, listes, citations, tableaux, images, liens, gras, italique, code.
Le HTML brut n'est pas interprété. Rejouable. Aucune entrée n'est ajoutée au menu ni à l'accueil : c'est le choix de Clément.
Sans dépendance ; la dernière étape appelle ouvrir_referencement.py (adresse canonique, partage, plan du site)."""
from html import escape
from pathlib import Path
import json
import re
import sys
import unicodedata

import ouvrir_referencement as R

DIST, SITE = R.DIST, R.SITE
GABARIT = 'sujets/correction-des-failles.html'  # en-tête et pied communs
T = {
    'fr': {'rubrique': 'Article', 'liste': 'Les articles', 'intro': 'Des lectures courtes tirées de l’observatoire, avec leurs sources et les fiches qui permettent de vérifier.',
           'desc_liste': 'Les articles de Bascule IA, l’observatoire gratuit des effets de l’IA : des lectures courtes, avec leurs sources et les fiches à consulter.',
           'maj': 'mis à jour le', 'fiches': 'Dans l’observatoire', 'sources': 'Sources', 'citer': 'Citer cet article', 'lien': 'Lien permanent', 'tous': 'Tous les articles',
           'par': 'par <a href="/qui-je-suis">Clément RICHIN</a>',
           'mois': 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()},
    'en': {'rubrique': 'Article', 'liste': 'Articles', 'intro': 'Short reads drawn from the observatory, with their sources and the pages that let you check.',
           'desc_liste': 'Articles from Bascule IA, the free observatory of the effects of AI: short reads, with their sources and the pages to consult.',
           'maj': 'updated on', 'fiches': 'In the observatory', 'sources': 'Sources', 'citer': 'Cite this article', 'lien': 'Permanent link', 'tous': 'All articles',
           'par': 'by <a href="/en/about">Clément RICHIN</a>',
           'mois': 'January February March April May June July August September October November December'.split()},
}


def e(x):
    return escape(str(x), quote=True)


# --- En-tête ---------------------------------------------------------------------------------------------------------
def scalaire(v):
    v = v.strip()
    if len(v) > 1 and v[0] == v[-1] and v[0] in '"\'':
        return v[1:-1].replace('\\"', '"') if v[0] == '"' else v[1:-1].replace("''", "'")
    return v


CLE_SOURCE = re.compile(r'(titre|title|nom|name|url|lien|date|organisme|note|limite)\s*:\s+(.*)', re.I)


def lire(fichier):
    t = fichier.read_text(encoding='utf-8-sig').replace('\r\n', '\n')
    m = re.match(r'---\n(.*?)\n---\n(.*)', t, re.S)
    if not m:
        raise SystemExit(f'{fichier.name} : en-tête « --- » absent.')
    d, cle = {}, None
    for brut in m[1].split('\n'):
        ligne = brut.strip()
        if not ligne or ligne.startswith('#'):
            continue
        k = re.match(r'([A-Za-z_]+):(?:\s+(.*))?$', brut)
        if k:
            cle, v = k[1], (k[2] or '').strip()
            if v in ('>', '|', '>-', '|-'):
                d[cle] = ''
            elif v.startswith('[') and v.endswith(']') and '](' not in v:
                d[cle] = [scalaire(x) for x in v[1:-1].split(',') if x.strip()]
            else:
                d[cle] = scalaire(v) if v else []
        elif cle and ligne.startswith('- ') and isinstance(d[cle], list):
            v = ligne[2:].strip()
            c = CLE_SOURCE.match(v)
            d[cle].append({c[1].lower(): scalaire(c[2])} if c else scalaire(v))
        elif cle and isinstance(d[cle], list) and d[cle] and isinstance(d[cle][-1], dict) and CLE_SOURCE.match(ligne):
            c = CLE_SOURCE.match(ligne)
            d[cle][-1][c[1].lower()] = scalaire(c[2])
        elif cle and isinstance(d[cle], str):
            d[cle] = (d[cle] + ' ' + ligne).strip()
        else:
            raise SystemExit(f'{fichier.name} : ligne d’en-tête non comprise : {brut!r}')
    for k in ('title', 'description', 'slug', 'date'):
        if not d.get(k) or not isinstance(d[k], str):
            raise SystemExit(f'{fichier.name} : « {k} » manque dans l’en-tête.')
    for k in ('title', 'description'):
        d[k] = d[k].replace("'", '’')
    corps = m[2]
    if fichier.name.endswith('.fr.md'):  # espaces insécables françaises : pas de « ? » ou de « % » seul en début de ligne
        def fines(x):
            return re.sub(r' (?=[?!;»%])| (?=:\s)|(?<=«) |(?<=\d) (?=\d{3}\b)', '\u00a0', x)
        d['title'], d['description'], corps = fines(d['title']), fines(d['description']), fines(corps)
    for k in ('sources', 'fiches'):
        if isinstance(d.get(k), str):
            d[k] = [d[k]]
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', d['slug']) or d['slug'] == 'index':
        raise SystemExit(f'{fichier.name} : slug en minuscules, chiffres et traits d’union.')
    for k in ('date', 'updated'):
        if d.get(k) and not re.fullmatch(r'\d{4}-\d\d-\d\d', d[k]):
            raise SystemExit(f'{fichier.name} : {k} au format AAAA-MM-JJ.')
    return d, corps


# --- Markdown --------------------------------------------------------------------------------------------------------
def adresse_sure(u):
    if not re.match(r'(?:https?://|mailto:|/(?!/)|#)', u):
        raise SystemExit(f'Lien refusé (attendu https://…, /page ou #ancre) : {u}')
    return u


def ligne_html(t):
    """Texte d'une ligne : code, images, liens, gras, italique, adresses nues. Le reste est échappé."""
    gardes = []

    def garder(h):
        gardes.append(h)
        return f'\x00{len(gardes) - 1}\x00'

    t = re.sub(r'`([^`]+)`', lambda m: garder(f'<code>{e(m[1])}</code>'), t)
    t = re.sub(r'!\[([^\]]*)\]\(([^)\s]+)\)', lambda m: garder(f'<img src="{e(adresse_sure(m[2]))}" alt="{e(m[1])}" loading="lazy">'), t)
    t = re.sub(r'\[([^\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+)\)', lambda m: garder(f'<a href="{e(adresse_sure(m[2]))}">{ligne_html(m[1])}</a>'), t)
    t = re.sub(r'<(https?://[^>\s]+)>|(?<![\w"])(https?://[^\s<>\x00]*[^\s<>\x00.,;:!?)»])', lambda m: garder(f'<a href="{e(m[1] or m[2])}">{e(m[1] or m[2])}</a>'), t)
    t = e(t).replace('&#x27;', '’')
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*([^*\s](?:[^*]*[^*\s])?)\*(?![\w*])|(?<!\w)_([^_\s](?:[^_]*[^_\s])?)_(?!\w)', lambda m: f'<em>{m[1] or m[2]}</em>', t)
    while '\x00' in t:
        t = re.sub('\x00(\\d+)\x00', lambda m: gardes[int(m[1])], t)
    return t


def ancre(t, vues):
    s = re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', t).encode('ascii', 'ignore').decode().lower()).strip('-') or 'partie'
    vues[s] = vues.get(s, 0) + 1
    return s if vues[s] == 1 else f'{s}-{vues[s]}'


PUCE = re.compile(r'(\s*)(?:[-*+]|(\d+)[.)])\s+(.*)')


def liste_html(lignes):
    """Liste à puces ou numérotée, avec sous-listes par retrait."""
    base = len(PUCE.match(lignes[0])[1])
    balise = 'ol' if PUCE.match(lignes[0])[2] else 'ul'
    items = []
    for l in lignes:
        m = PUCE.match(l)
        if m and len(m[1]) <= base:
            items.append([m[3], []])
        elif m or items[-1][1]:
            items[-1][1].append(l)
        else:
            items[-1][0] += ' ' + l.strip()
    return f'<{balise}>' + ''.join(f'<li>{ligne_html(t)}{liste_html(s) if s else ""}</li>' for t, s in items) + f'</{balise}>'


def corps_html(md, titre):
    h, vues = [], {}
    md = re.sub(r'<!--.*?-->', '', md, flags=re.S)
    lignes, i = md.split('\n'), 0
    while i < len(lignes):
        l = lignes[i]
        if not l.strip():
            i += 1
        elif l.startswith('```'):
            j = i + 1
            while j < len(lignes) and not lignes[j].startswith('```'):
                j += 1
            h.append('<pre><code>' + e('\n'.join(lignes[i + 1:j])) + '</code></pre>')
            i = j + 1
        elif re.match(r'#{1,6}\s', l):
            n, t = len(l) - len(l.lstrip('#')), l.lstrip('#').strip().rstrip('#').strip()
            if not (n == 1 and not h):  # le titre de l'en-tête sert de titre de page
                n = max(2, min(n, 4))
                h.append(f'<h{n} id="{ancre(t, vues)}">{ligne_html(t)}</h{n}>')
            i += 1
        elif re.fullmatch(r'\s*(?:-{3,}|\*{3,}|_{3,})\s*', l):
            h.append('<hr>')
            i += 1
        elif l.startswith('>'):
            j = i
            while j < len(lignes) and lignes[j].startswith('>'):
                j += 1
            h.append('<blockquote>' + corps_html('\n'.join(x.lstrip('>').removeprefix(' ') for x in lignes[i:j]), '') + '</blockquote>')
            i = j
        elif l.lstrip().startswith('|') and i + 1 < len(lignes) and re.fullmatch(r'\s*\|?[\s:|-]+\|?\s*', lignes[i + 1]):
            cellules = lambda x: [c.replace('\\|', '|').strip() for c in re.split(r'(?<!\\)\|', x.strip().strip('|'))]
            j = i + 2
            while j < len(lignes) and lignes[j].lstrip().startswith('|'):
                j += 1
            h.append('<div class="ar-table"><table><thead><tr>' + ''.join(f'<th scope="col">{ligne_html(c)}</th>' for c in cellules(l)) + '</tr></thead><tbody>'
                     + ''.join('<tr>' + ''.join(f'<td>{ligne_html(c)}</td>' for c in cellules(x)) + '</tr>' for x in lignes[i + 2:j]) + '</tbody></table></div>')
            i = j
        elif PUCE.match(l):
            j = i + 1
            while j < len(lignes) and lignes[j].strip() and not re.match(r'#{1,6}\s|>|```', lignes[j]):
                j += 1
            h.append(liste_html(lignes[i:j]))
            i = j
        else:
            j = i + 1
            while j < len(lignes) and lignes[j].strip() and not re.match(r'#{1,6}\s|>|```|\|', lignes[j]) and not PUCE.match(lignes[j]):
                j += 1
            h.append('<p>' + ligne_html(' '.join(x.strip() for x in lignes[i:j])) + '</p>')
            i = j
    return ''.join(h)


# --- Pages -----------------------------------------------------------------------------------------------------------
def fichier(lang, nom):
    return DIST / ('en' if lang == 'en' else '') / 'articles' / f'{nom}.html'


def chemin(lang, nom):
    return ('/en' if lang == 'en' else '') + '/articles/' + ('' if nom == 'index' else nom)


def date_longue(j, lang):
    a, m, k = j.split('-')
    return f'{"1er" if lang == "fr" and k == "01" else int(k)} {T[lang]["mois"][int(m) - 1]} {a}'


def fiche(ref, lang):
    """Lien vers une fiche du site, avec son titre lu dans la page (l'anglais si elle existe)."""
    ref = scalaire(ref)
    m = re.match(r'(SC-\d{3}|EV[TP]-[A-Z0-9-]+)', ref)
    if m and m[1].startswith('SC'):
        page = {s['id']: s['page'] for s in json.loads((DIST / 'data/scenarios-actifs.json').read_text(encoding='utf-8'))['active']}.get(m[1])
    elif m:
        page = '/evenements/' + m[1].lower()
    else:
        page = re.sub(r'\.html$', '', re.sub(r'^https://bascule-ia\.org', '', ref)).removeprefix('/en')
    if not page or not page.startswith('/'):
        raise SystemExit(f'Fiche inconnue : {ref}')
    nu, _, a = page.partition('#')
    for pre in (['/en', ''] if lang == 'en' else ['']):
        f = DIST / ((pre + nu).lstrip('/') + '.html')
        if f.exists():
            h = f.read_text(encoding='utf-8')
            t = a and re.search(rf'id="{re.escape(a)}".*?<h[2-5][^>]*>(.*?)</h', h, re.S)
            t = t or re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S)
            return f'<li><a href="{pre}{page}">{e(R.texte(t[1]))}</a>{" · " + m[1] if m else ""}</li>'
    raise SystemExit(f'Fiche introuvable sur le site : {ref}')


def source(s):
    if isinstance(s, str):
        return f'<li>{ligne_html(s)}</li>'
    titre = s.get('titre') or s.get('title') or s.get('nom') or s.get('name') or s.get('url') or s.get('lien')
    url, org = s.get('url') or s.get('lien'), s.get('organisme')
    h = f'<a href="{e(adresse_sure(url))}">{e(titre)}</a>' if url else e(titre)
    suite = ''.join(f' {ligne_html(s[k])}' for k in ('note', 'limite') if s.get(k))
    return f'<li>{e(org) + " : " if org else ""}{h}{" (" + e(s["date"]) + ")" if s.get("date") else ""}{"." if suite else ""}{suite}</li>'


STYLE = '''<style>.ar{max-width:46rem}body[data-bascule-page=document] .ar h3{font-size:1.35rem;line-height:1.25;letter-spacing:-.01em;margin:1.8rem 0 .6rem}.ar p,.ar li{font-size:1.08rem;line-height:1.65}.ar h2{margin-top:2.2rem}.ar img{max-width:100%;height:auto}.ar blockquote{margin:1.4rem 0;padding:.2rem 0 .2rem 1.1rem;border-left:4px solid var(--accent)}.ar pre{overflow-x:auto;background:var(--soft);padding:1rem}.ar-table{overflow-x:auto;margin:1.2rem 0}.ar table{border-collapse:collapse;width:100%}.ar th,.ar td{text-align:left;vertical-align:top;padding:.5rem .7rem;border-bottom:1px solid var(--line)}.ar a{overflow-wrap:anywhere}.ar .intro{font-size:1.25rem;line-height:1.5}.ar-liste{list-style:none;padding:0;max-width:46rem}.ar-liste li{padding:1.1rem 0;border-top:1px solid var(--line)}.ar-liste h2{margin:.2rem 0 .4rem}.ar-liste p{margin:0}</style>'''


def habiller(lang, nom, titre, desc, contenu, bilingue, ld=''):
    g = (DIST / ('en' if lang == 'en' else '') / GABARIT).read_text(encoding='utf-8')
    nav = re.search(r'<!-- BASCULE NAV START -->.*?<!-- BASCULE NAV END -->', g, re.S)[0]
    pied = re.search(r'<!-- BASCULE PIED START -->.*?<!-- BASCULE PIED END -->', g, re.S)[0]
    autre = 'fr' if lang == 'en' else 'en'
    # Sans traduction, le sélecteur mène à l'accueil de l'autre langue.
    cible = chemin(autre, nom) if bilingue else ('/en' if autre == 'en' else '/')
    nav = re.sub(rf'<a href="[^"]*" lang="{autre}"', f'<a href="{cible}" lang="{autre}"', nav).replace(' aria-current="page"', '')
    if f'<a href="{cible}" lang="{autre}"' not in nav:
        raise SystemExit('Sélecteur de langue introuvable dans le gabarit ' + GABARIT)
    alt = ''
    if bilingue:
        fr, en = SITE + chemin('fr', nom), SITE + chemin('en', nom)
        alt = (f'<!-- BASCULE HREFLANG START --><link rel="alternate" hreflang="fr" href="{fr}"><link rel="alternate" hreflang="en" href="{en}">'
               f'<link rel="alternate" hreflang="x-default" href="{fr}"><!-- BASCULE HREFLANG END -->')
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<meta name="author" content="Clément RICHIN"><meta name="description" content="{e(desc)}"><title>{e(titre)} · Bascule IA</title>'
            f'<link rel="stylesheet" href="/style.css"><link data-bascule-charte rel="stylesheet" href="/bascule-charte.css?v=20261213a">{alt}{ld}{STYLE}</head>'
            f'<body data-bascule-page="document">{nav}<main class="standalone">{contenu}</main><script src="/app.js"></script>{pied}</body></html>\n')


def donnees_article(d, lang):
    """Balisage Article : https://developers.google.com/search/docs/appearance/structured-data/article"""
    return {'@context': 'https://schema.org', '@type': 'Article', 'headline': d['title'], 'description': d['description'], 'inLanguage': lang,
            'url': SITE + chemin(lang, d['slug']), 'mainEntityOfPage': SITE + chemin(lang, d['slug']), 'image': [],
            'datePublished': d['date'] + 'T08:00:00+01:00', 'dateModified': (d.get('updated') or d['date']) + 'T08:00:00+01:00',
            'author': [R.CREATEUR], 'publisher': R.CREATEUR, 'license': R.LICENCE, 'isAccessibleForFree': True}


def balise(donnees):
    return R.script_ld(donnees).replace('ld+json"', 'ld+json" data-bascule-article', 1)


def article(d, md, lang, bilingue):
    t, slug = T[lang], d['slug']
    maj = d.get('updated')
    h = [f'<article class="ar"><p class="eyebrow">{t["rubrique"]} · {date_longue(d["date"], lang)}{" · " + t["maj"] + " " + date_longue(maj, lang) if maj else ""} · {t["par"]}</p>',
         f'<h1>{e(d["title"])}</h1><p class="intro">{e(d["description"])}</p>', corps_html(md, d['title'])]
    if d.get('fiches'):
        h.append(f'<section id="fiches"><h2>{t["fiches"]}</h2><ul>' + ''.join(fiche(f, lang) for f in d['fiches']) + '</ul></section>')
    if d.get('sources'):
        h.append(f'<section id="sources"><h2>{t["sources"]}</h2><ol>' + ''.join(source(s) for s in d['sources']) + '</ol></section>')
    adresse = SITE + chemin(lang, slug)
    h.append(f'<div class="citation"><b>{t["citer"]}</b><p>Clément RICHIN · Bascule IA · {e(d["title"])} · {d["date"]} · <a href="{adresse}">{t["lien"]}</a></p></div>'
             f'<p><a class="text-link" href="{chemin(lang, "index")}">{t["tous"]}</a></p></article>')
    return habiller(lang, slug, d['title'], d['description'], ''.join(h), bilingue, balise(donnees_article(d, lang)))


def listes():
    """Refait les deux pages de liste à partir des articles en ligne ; sans article, pas de page de liste."""
    publies = {}
    for lang in T:
        publies[lang] = []
        for f in fichier(lang, 'index').parent.glob('*.html'):
            if f.name != 'index.html':
                publies[lang].append(json.loads(re.search(r'data-bascule-article>(.*?)</script>', f.read_text(encoding='utf-8'), re.S)[1]))
        publies[lang].sort(key=lambda a: (a['datePublished'], a['url']), reverse=True)
    for lang, l in publies.items():
        f = fichier(lang, 'index')
        if not l:
            f.unlink(missing_ok=True)
            if f.parent.exists() and not any(f.parent.iterdir()):
                f.parent.rmdir()
            continue
        t = T[lang]
        contenu = f'<p class="eyebrow">Bascule IA</p><h1>{t["liste"]}</h1><p class="intro">{t["intro"]}</p><ul class="ar-liste">' + ''.join(
            f'<li><p class="eyebrow">{date_longue(a["datePublished"][:10], lang)}</p><h2><a href="{a["url"].removeprefix(SITE)}">{e(a["headline"])}</a></h2><p>{e(a["description"])}</p></li>' for a in l) + '</ul>'
        f.write_text(habiller(lang, 'index', t['liste'], t['desc_liste'], contenu, all(publies.values())), encoding='utf-8')
    return publies


def poser_images():
    """L'image du balisage Article est celle du partage : propre à l'article si elle a été produite, sinon celle du site."""
    for lang in T:
        for f in fichier(lang, 'index').parent.glob('*.html'):
            h = f.read_text(encoding='utf-8')
            m = re.search(r'<script type="application/ld\+json" data-bascule-article>(.*?)</script>', h, re.S)
            if m:
                d = json.loads(m[1])
                d['image'] = [R.image(f.relative_to(DIST).as_posix(), lang == 'en')[0]]
                f.write_text(h.replace(m[0], balise(d), 1), encoding='utf-8')


def main():
    dates = {}
    if sys.argv[1:2] == ['--retirer'] and len(sys.argv) > 2:
        for slug in sys.argv[2:]:
            for lang in T:
                fichier(lang, slug).unlink(missing_ok=True)
                for img in R.PARTAGE.glob(f'articles-{slug}-{lang}-20??-??-??.png'):
                    img.unlink()
    elif len(sys.argv) == 2 and Path(sys.argv[1]).is_dir():
        lus = {}
        for f in sorted(Path(sys.argv[1]).glob('*.md')):
            m = re.fullmatch(r'(.+)\.(fr|en)\.md', f.name)
            if not m:
                print('Ignoré (attendu <slug>.fr.md ou <slug>.en.md) :', f.name)
                continue
            d, md = lire(f)
            if d['slug'] != m[1]:
                raise SystemExit(f'{f.name} : le slug de l’en-tête est « {d["slug"]} ».')
            lus[m[1], m[2]] = d, md
        if not lus:
            raise SystemExit('Aucun article dans ce dossier.')
        pages = {}  # tout est vérifié avant d'écrire
        for (slug, lang), (d, md) in lus.items():
            autre = 'fr' if lang == 'en' else 'en'
            bilingue = (slug, autre) in lus or fichier(autre, slug).exists()
            if not bilingue:
                print(f'{slug} : pas de version « {autre} », publié sans lien entre les langues.')
            pages[fichier(lang, slug)] = article(d, md, lang, bilingue)
            dates[SITE + chemin(lang, slug)] = d.get('updated') or d['date']
        for f, h in pages.items():
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(h, encoding='utf-8')
    else:
        raise SystemExit(__doc__)
    publies = listes()
    for lang, l in publies.items():
        if l:
            dates[SITE + chemin(lang, 'index')] = max(a['dateModified'][:10] for a in l)
    poser_images()
    R.tout_ouvrir(dates)
    print(f'Articles en ligne : {len(publies["fr"])} en français, {len(publies["en"])} en anglais.')


if __name__ == '__main__':
    main()
