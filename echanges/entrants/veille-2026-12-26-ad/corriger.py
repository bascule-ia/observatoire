"""26/12/2026 (ad) : parité anglaise (passe 25k). SC-111 : la vérification du 07/12, déjà dite en français, est reportée.
Pages sujets Sciences et Industrie : les cartes des scénarios archivés SC-081 et SC-042 laissent place à SC-153 et SC-152,
et la section « Frontières technologiques » de la page française est reprise. Titres lus dans le dossier anglais.
Aucune probabilité, estimation, seuil ni état changé. Idempotent. Usage : python3 -I -B <ce fichier>
"""
import os, re

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../../..')
lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)

p = 'dist/en/scenarios/sc-111.html'
ecrire(p, lire(p).replace('(figure taken from summaries, to be re-checked)',
                          '(figure taken from summaries; confirmed on 7 December by an extract of the report)'))

dossier = lire('dist/en/sujets/frontieres-technologiques.html')


def carte(code):
    titre = re.search(r'<article class="front-card" id="%s">.*?<h3>(.*?)</h3>' % code, dossier, re.S)[1]
    fr = re.search(r'data-scenario="%s">.*?</article>' % code, source, re.S)[0]
    horizon = re.search(r'Horizon exploratoire : ([^<]+)', fr)[1]
    url = '/en/sujets/frontieres-technologiques#' + code
    return (f'<article class="future-option" data-scenario="{code}"><span class="outlook mix">Conditional effects</span>'
            f'<span class="assessment-badge status-S">Exploratory · not quantified</span><h5><a href="{url}">{titre}</a></h5>'
            f'<p class="fnote">Exploratory horizon: {horizon}</p><a class="text-link" href="{url}">Mechanism, evidence, monitoring and limitations</a></article>')


for page, vieux, neuf, section in (('sciences', 'SC-081', 'SC-153', ('SC-172', 'SC-173', 'SC-174')),
                                   ('industrie', 'SC-042', 'SC-152', ('SC-154', 'SC-159', 'SC-163', 'SC-169'))):
    source, p = lire(f'dist/sujets/{page}.html'), f'dist/en/sujets/{page}.html'
    t = lire(p)
    t = re.sub(r'<article class="future-option" data-scenario="%s">.*?</article>' % vieux, lambda _: carte(neuf), t, flags=re.S)
    if f'data-scenario="{section[0]}"' not in t:
        bloc = ('<section class="pathway-links"><h2>Technology frontiers — new scenarios</h2>'
                '<p><a href="/en/sujets/frontieres-technologiques">Cross-cutting report, sources and archives</a></p>'
                '<div class="future-options">' + ''.join(map(carte, section)) + '</div></section>')
        t, k = re.subn(r'</h1>', lambda _: '</h1>' + bloc, t, count=1)
        assert k == 1, p
    assert vieux not in t and f'data-scenario="{neuf}"' in t, p
    ecrire(p, t)
