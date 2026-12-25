"""Version anglaise complète de Bascule IA et sélecteur de langue FR / EN (demande de Clément du 7/12/2026).

Usage : python3 -B bascule-ia/echanges/outils/langues_en.py <dossier dist> [--rapport <fichier.json>]

À lancer après traduire_en.py. Le script :
1. crée la page anglaise de chaque page française qui n'en a pas (événements, bibliothèque…),
   à partir de la page française (même présentation, mêmes balises), traduite par la mémoire
   bascule-ia/traduction/memoire-en.json ; une page n'est créée que si tout son texte est
   couvert par la mémoire : une page à moitié française n'est jamais publiée ;
   les pages créées portent le marqueur PAGE_CREEE et sont recréées à chaque passage ;
2. pointe les liens internes des pages anglaises vers les pages anglaises quand elles existent ;
3. pose dans le menu de chaque page le sélecteur FR / EN vers la page équivalente
   (l'accueil de l'autre langue quand la page n'a pas d'équivalent) ;
4. ajoute les liens hreflang et met les nouvelles pages anglaises dans sitemap.xml.
Rejouable : les blocs posés sont délimités par des commentaires et remplacés à chaque passage.
"""
import argparse
import html
import json
import pathlib
import posixpath
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import accueil_en  # noqa: E402
import ouvrir_referencement as R  # noqa: E402
import traduire_en as T  # noqa: E402

SITE = 'https://bascule-ia.org'
PAGE_CREEE = '<!-- BASCULE PAGE ANGLAISE CREEE DEPUIS LE FRANCAIS -->'
# Pages anglaises écrites à la main, à une autre adresse que en/<page française>.
PAIRES = {
    'index.html': 'en.html',
    'qui-je-suis.html': 'en/about.html',
    'emploi-choix.html': 'en/employment-choices.html',
    'analyses/A-fonctions.html': 'analyses/A-functions-en.html',
    'analyses/analyse-complete-fr.html': 'analyses/analyse-complete-en.html',
}
# Pages dont le contenu est produit par des données en JavaScript non traduites : pas de copie anglaise.
EXCLUES = {'arbre.html', 'exploration-detaillee.html', 'analyses/recit.html'}
# Pages anglaises gardées telles quelles : l'accueil (accueil_en.py) et les analyses rédigées à part.
GARDEES = {'index.html', 'analyses/A-fonctions.html', 'analyses/analyse-complete-fr.html'}
ATTR_LIEN = re.compile(r'''(\s(?:href|src)=)(["'])(.*?)\2''', re.S | re.I)


def cle(rel):
    """Chemin de page sans « .html » (clé d'adresse) : 'evenements/x', 'index'."""
    return rel[:-5] if rel.endswith('.html') else rel


def adresse(rel):
    k = cle(rel)
    if k == 'index':
        return SITE + '/'
    if k.endswith('/index'):
        return SITE + '/' + k[:-5]
    return SITE + '/' + k


def chemin_public(rel):
    return adresse(rel)[len(SITE):] or '/'


def est_anglaise(rel):
    return rel == 'en.html' or rel.startswith('en/') or rel in PAIRES.values()


def resoudre(val, rel_page):
    """Chemin absolu du site visé par un lien interne, ou None (externe, ancre, données…)."""
    if re.match(r'(?:[a-z][a-z0-9+.-]*:|//|#)', val, re.I) and not val.startswith(SITE):
        return None
    if val.startswith(SITE):
        val = val[len(SITE):] or '/'
    if val.startswith('/'):
        return val
    return posixpath.normpath(posixpath.join('/' + posixpath.dirname(rel_page), val)) + ('/' if val.endswith('/') else '')


def page_visee(chemin, pages):
    """Page HTML (chemin relatif dans dist) servie à ce chemin, ou None."""
    p = chemin.split('#')[0].split('?')[0].lstrip('/')
    for essai in ([p + 'index.html'] if p.endswith('/') or p == '' else [p, p + '.html', p + '/index.html']):
        if essai in pages:
            return essai
    return None


def relier(texte, rel_page, pages, fr_vers_en):
    """Liens internes d'une page anglaise : vers la page anglaise équivalente quand elle existe."""
    def balise(m):
        b = m.group(0)
        if re.search(r'\s(?:lang|hreflang)=', b, re.I):
            return b  # lien de langue explicite : laissé tel quel

        def attr(a):
            val = html.unescape(a.group(3))
            chemin = resoudre(val, rel_page)
            if chemin is None:
                return a.group(0)
            cible = page_visee(chemin, pages)
            suite = ''
            for sep in ('?', '#'):
                if sep in val:
                    suite = val[val.index(sep):]
                    break
            if cible and cible in fr_vers_en:
                nouveau = chemin_public(fr_vers_en[cible]) + suite
            elif re.match(r'(?:[a-z]+:|/)', val, re.I) and not val.startswith(SITE):
                return a.group(0)  # déjà absolu et sans équivalent : inchangé
            else:
                nouveau = (chemin_public(cible) + suite) if cible else chemin
            return f'{a.group(1)}{a.group(2)}{html.escape(nouveau, quote=True)}{a.group(2)}'
        return ATTR_LIEN.sub(attr, b)
    sortie = []
    for m in T.JETON.finditer(texte):
        b = m.group(1)
        if b is not None and b.lower().startswith('<script'):
            # Seule la balise ouvrante : un src relatif serait cherché sous /en/, où il n'existe pas.
            sortie.append(re.sub(r'\A<[^>]*>', balise, b))
        elif b is not None and not b.startswith(('<style', '<!--', '<STYLE')):
            sortie.append(balise(m))
        else:
            sortie.append(m.group(0))
    return ''.join(sortie)


def entete_anglaise(texte, rel_fr, rel_en):
    texte = re.sub(r'<html\b([^>]*)\blang=("?)fr\2(?=[\s>])', r'<html\1lang=\2en\2', texte, count=1)
    texte = texte.replace('content="fr_FR"', 'content="en_GB"')
    for attr in ('href', 'content'):
        texte = texte.replace(f'{attr}="{adresse(rel_fr)}"', f'{attr}="{adresse(rel_en)}"')
    return PAGE_CREEE + '\n' + texte if not texte.startswith(PAGE_CREEE) else texte


BLOC = re.compile(r'<!-- BASCULE LANGUE START -->.*?<!-- BASCULE LANGUE END -->', re.S)
BLOC_TETE = re.compile(r'<!-- BASCULE HREFLANG START -->.*?<!-- BASCULE HREFLANG END -->', re.S)


def selecteur(texte, langue, lien_fr, lien_en):
    texte = BLOC.sub('', texte)
    fr = f'<a href="{lien_fr}" lang="fr" hreflang="fr">FR</a>'
    en = f'<a href="{lien_en}" lang="en" hreflang="en">EN</a>'
    if langue == 'fr':
        fr = '<b lang="fr" aria-current="true">FR</b>'
    else:
        en = '<b lang="en" aria-current="true">EN</b>'
    etiquette = 'Langue' if langue == 'fr' else 'Language'
    corps = f'{fr}<span aria-hidden="true">/</span>{en}'
    # Menu commun (bascule-nav) : bloc à droite du menu ; sur téléphone, sur la ligne du logo.
    m = re.search(r'<nav\b[^>]*bascule-nav[^>]*>.*?</ul>', texte, re.S)
    if m:
        bloc = ('<!-- BASCULE LANGUE START --><style>.bascule-langue{display:flex;gap:.35em;align-items:center;font-size:15px;white-space:nowrap}'
                '.bascule-langue a{color:inherit;text-decoration:none}.bascule-langue a:hover{text-decoration:underline}'
                '@media(max-width:860px){.bascule-nav ul{order:2}.bascule-langue{order:1;margin-left:auto}}</style>'
                f'<div class="bascule-langue" role="group" aria-label="{etiquette}">{corps}</div><!-- BASCULE LANGUE END -->')
        return texte[:m.end()] + bloc + texte[m.end():]
    # Menu de l'accueil : bloc après le menu ; sur téléphone, sur la ligne du logo.
    m = re.search(r'<nav\b[^>]*(?:Navigation principale|Main navigation)[^>]*>.*?</nav>', texte, re.S)
    if m:
        bloc = ('<!-- BASCULE LANGUE START --><style>.bascule-langue{display:flex;gap:.35em;align-items:center;font-size:16px;white-space:nowrap}'
                '.bascule-langue a{text-decoration:none}.bascule-langue a:hover{text-decoration:underline}'
                '@media(max-width:860px){header nav{order:2}.bascule-langue{order:1}}</style>'
                f'<div class="bascule-langue" role="group" aria-label="{etiquette}">{corps}</div><!-- BASCULE LANGUE END -->')
        return texte[:m.end()] + bloc + texte[m.end():]
    # Ancien menu des pages anglaises (author-nav) : bloc « lang » existant remplacé.
    m = re.search(r'<nav class="author-nav"[^>]*>.*?</nav>', texte, re.S)
    if m:
        nav = re.sub(r'<div class="lang">.*?</div>', '', m.group(0), flags=re.S)
        actif = {langue: ' class="active"'}
        div = ('<!-- BASCULE LANGUE START --><div class="lang">'
               f'<a href="{lien_fr}" lang="fr" hreflang="fr"{actif.get("fr", "")}>FR</a>'
               f'<a href="{lien_en}" lang="en" hreflang="en"{actif.get("en", "")}>EN</a>'
               '</div><!-- BASCULE LANGUE END -->')
        nav = nav[:-len('</nav>')] + div + '</nav>'
        return texte[:m.start()] + nav + texte[m.end():]
    return texte


def hreflang(texte, rel_fr, rel_en):
    texte = BLOC_TETE.sub('', texte)
    bloc = ('<!-- BASCULE HREFLANG START -->'
            f'<link rel="alternate" hreflang="fr" href="{adresse(rel_fr)}">'
            f'<link rel="alternate" hreflang="en" href="{adresse(rel_en)}">'
            f'<link rel="alternate" hreflang="x-default" href="{adresse(rel_fr)}">'
            '<!-- BASCULE HREFLANG END -->')
    return texte.replace('</head>', bloc + '</head>', 1) if '</head>' in texte else texte


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('dist')
    ap.add_argument('--rapport')
    a = ap.parse_args()
    dist = pathlib.Path(a.dist)
    fr_en, rempl, motifs = T.charger()
    lire = lambda rel: (dist / rel).read_text(encoding='utf-8')  # noqa: E731

    # Pages créées lors d'un passage précédent : retirées puis recréées.
    for p in sorted(dist.rglob('*.html')):
        if p.read_text(encoding='utf-8').startswith(PAGE_CREEE):
            p.unlink()
    # Accueil anglais et ses données, reconstruits depuis l'accueil français (accueil_en.py).
    manque_accueil = {}
    accueil_ok = accueil_en.construire(dist, fr_en, rempl, motifs, manque_accueil, entete_anglaise)
    pages = {p.relative_to(dist).as_posix() for p in dist.rglob('*.html')}
    francaises = sorted(r for r in pages if not est_anglaise(r))
    fr_vers_en = {}
    for fr in francaises:
        en = PAIRES.get(fr, 'en/' + fr)
        if en in pages:
            fr_vers_en[fr] = en

    # 1. Pages anglaises recréées depuis la page française actuelle (même présentation),
    #    traduites en entier (mode strict). Si un texte manque : une page anglaise déjà en
    #    place est gardée telle quelle, une page nouvelle n'est pas publiée.
    T.STRICT = True
    manquants, creees = {}, {}
    for fr in francaises:
        if fr in EXCLUES or fr in GARDEES:
            continue
        en = PAIRES.get(fr, 'en/' + fr)
        texte = entete_anglaise(lire(fr), fr, en)
        manque = {}
        traduit = T.traduire_page(texte, fr_en, rempl, motifs, manque, en)
        if manque:
            for k, v in manque.items():
                manquants.setdefault(k, set()).update(v)
            continue
        # Le logo garde le nom propre « Bascule IA ».
        traduit = re.sub(r'(class="bascule-logo"[^>]*>\s*Bascule\s*<b>)AI(</b>)', r'\1IA\2', traduit)
        # Texte du lien externe de la page « Qui je suis » (les textes de liens externes ne sont pas traduits).
        traduit = traduit.replace('>Me contacter sur LinkedIn<', '>Contact me on LinkedIn<')
        creees[en] = traduit
        fr_vers_en[fr] = en
    T.STRICT = False
    pages |= set(creees)
    en_vers_fr = {v: k for k, v in fr_vers_en.items()}

    # 2. Liens internes des pages anglaises, puis 3. sélecteur et hreflang partout.
    for rel in sorted(pages):
        p = dist / rel
        texte = creees[rel] if rel in creees else p.read_text(encoding='utf-8')
        avant = texte
        if est_anglaise(rel):
            rel_fr = en_vers_fr.get(rel)
            if rel in creees:
                # Liens relatifs de la page française : résolus depuis son emplacement d'origine.
                texte = relier(texte, rel_fr, pages, fr_vers_en)
            else:
                texte = relier(texte, rel, pages, fr_vers_en)
            texte = selecteur(texte, 'en', chemin_public(rel_fr) if rel_fr else '/', chemin_public(rel))
            texte = hreflang(texte, rel_fr, rel) if rel_fr else BLOC_TETE.sub('', texte)
        else:
            rel_en = fr_vers_en.get(rel)
            texte = selecteur(texte, 'fr', chemin_public(rel), chemin_public(rel_en) if rel_en else '/en')
            texte = hreflang(texte, rel, rel_en) if rel_en else BLOC_TETE.sub('', texte)
        # Liens internes sans « .html » (Cloudflare redirige /page.html vers /page ; règle du 7/12).
        texte = R.LIEN.sub(R.sans_extension, texte)
        if texte != avant or rel in creees:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(texte, encoding='utf-8')

    # 4. Plan du site : chaque page anglaise créée y figure.
    plan = dist / 'sitemap.xml'
    if plan.exists():
        s = plan.read_text(encoding='utf-8')
        s = re.sub(r'<url><loc>[^<]*</loc></url><!-- en-creee -->\n', '', s)
        ajout = ''.join(f'<url><loc>{html.escape(adresse(r))}</loc></url><!-- en-creee -->\n'
                        for r in sorted(creees) if f'<loc>{html.escape(adresse(r))}</loc>' not in s)
        plan.write_text(s.replace('</urlset>', ajout + '</urlset>'), encoding='utf-8')

    for k, v in manque_accueil.items():
        manquants.setdefault(k, set()).update(v)
    print('Accueil anglais : ' + ('reconstruit.' if accueil_ok else
          f'non reconstruit, {len(manque_accueil)} textes manquants (version précédente gardée).'))
    car = sum(len(k) for k in manquants)
    reste = len([f for f in francaises if f not in fr_vers_en])
    print(f'Langues : {len(creees)} pages anglaises créées ; {reste} pages françaises encore sans version anglaise ; '
          f'{len(manquants)} textes à traduire ({car} caractères).')
    if a.rapport:
        pathlib.Path(a.rapport).write_text(json.dumps(
            {k: sorted(v) for k, v in sorted(manquants.items())}, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()
