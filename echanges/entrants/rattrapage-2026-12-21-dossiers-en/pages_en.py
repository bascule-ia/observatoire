"""Version anglaise des deux dossiers du 12/12/2026 (frontières technologiques, opacité humaine : SC-152 à SC-180), lot 2 du rattrapage
choisi par Clément le 21/12/2026. Traduit chaque texte de la page française avec traductions-en.json (clé = texte FR exact), pose l'en-tête
et le pied du site (sélecteur FR/EN) sur les pages FR et EN, et fait pointer les liens internes vers /en. Idempotent.
Usage, depuis la racine du dépôt public : python3 -I echanges/entrants/rattrapage-2026-12-21-dossiers-en/pages_en.py"""
import html, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(ICI, '../../..')) + '/dist/'
TR = json.load(open(os.path.join(ICI, 'traductions-en.json'), encoding='utf-8'))
PAGES = ['opacite-humaine', 'frontieres-technologiques']


def lire(p):
    return open(p, encoding='utf-8', newline='').read()


def gabarit(en, nom, titre, desc):
    ref = lire(R + ('en/' if en else '') + 'sujets/economie.html')
    tete, pied = ref[:ref.index('<main')], ref[ref.index('</main>') + 7:]
    tete = re.sub(r'<title>.*?</title>', lambda m: '<title>' + html.escape(titre, quote=False) + '</title>', tete, count=1)
    tete = re.sub(r'<meta name="description" content="[^"]*">', lambda m: '<meta name="description" content="' + html.escape(desc) + '">', tete, count=1)
    tete = tete.replace('sujets/economie', 'sujets/' + nom).replace(' aria-current="page"', '')
    return tete, pied


def traduire_main(m):
    def txt(t):
        s = html.unescape(t).strip()
        if not s or s not in TR:
            return t
        a = t[:len(t) - len(t.lstrip())]; b = t[len(t.rstrip()):]
        return a + html.escape(TR[s], quote=False) + b
    parts = re.split(r'(<[^>]+>)', m)
    out = [p if p.startswith('<') else txt(p) for p in parts]
    m = ''.join(out)
    m = re.sub(r'href="/(scenarios|sujets|fiches|impacts|decisions|selection|bibliotheque)', r'href="/en/\1', m)
    return m


def main():
    for nom in PAGES:
        fr = lire(R + 'sujets/' + nom + '.html')
        main_fr = fr[fr.index('<main'):fr.index('</main>') + 7]
        tfr = html.unescape(re.search(r'<title>(.*?)</title>', fr).group(1))
        dfr = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', fr).group(1))
        # Page FR : en-tête et pied du site (sélecteur de langue), contenu inchangé
        t, p = gabarit(False, nom, tfr, dfr)
        open(R + 'sujets/' + nom + '.html', 'w', encoding='utf-8', newline='').write(t + main_fr + p)
        # Page EN
        t, p = gabarit(True, nom, TR.get(tfr, tfr), TR.get(dfr, dfr))
        main_en = traduire_main(main_fr)
        os.makedirs(R + 'en/sujets', exist_ok=True)
        open(R + 'en/sujets/' + nom + '.html', 'w', encoding='utf-8', newline='').write(t + main_en + p)
        reste = [s for s in (html.unescape(x).strip() for x in re.split(r'<[^>]+>', main_en)) if re.search(r"\b(le|la|les|des|du|une|est|et|pas|sur)\b", s)]
        sm = lire(R + 'sitemap.xml')
        for u in ('sujets/' + nom, 'en/sujets/' + nom):
            if '<loc>https://bascule-ia.org/' + u + '</loc>' not in sm:
                sm = sm.replace('</urlset>', '<url><loc>https://bascule-ia.org/' + u + '</loc><lastmod>2026-12-21</lastmod></url>\n</urlset>')
        open(R + 'sitemap.xml', 'w', encoding='utf-8', newline='').write(sm)
        print(nom, 'textes restés en français :', len(reste), reste[:5])


if __name__ == '__main__':
    main()
