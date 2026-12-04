"""Réinstalle les fiches SC-117, SC-126, SC-129, SC-130 et SC-137 et leurs cartes d'évaluation après la veille du 4 décembre 2026. Idempotent.
Usage, depuis la racine de CAP, après fusion/build.py :
  python3 -I bascule-ia/echanges/entrants/veille-2026-12-04-nordiques-pays-bas/installer.py
"""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '../hypothese-2026-12-04-usage-officieux'))
from gabarit_pages import transform, transform_en  # noqa: E402
from installer_pages_sc137 import F, L, lire, ecrire, site  # noqa: E402

PAGES = ['sc-117', 'sc-126', 'sc-129', 'sc-130', 'sc-137']


def main():
    for en in (False, True):
        p = 'en/' if en else ''
        for s in PAGES:
            rel = p + 'scenarios/' + s + '.html'
            h = (transform_en if en else transform)(lire(F + rel), lire(L + rel), rel[:-5])
            ecrire(L + rel, h)
        r = p + 'selection.html'
        h = lire(L + r)
        for s in PAGES:
            lien = '/' + p + 'scenarios/' + s + '.html#evaluation'
            motif = r'<article class="assessment-card"[^>]*>(?:(?!<article).)*?' + re.escape(lien) + r'.*?</article>'
            trouve = re.search(motif, lire(F + r), re.S)
            m = re.search(motif, h, re.S)
            if trouve and m:
                h = h[:m.start()] + site(trouve.group(0)) + h[m.end():]
        ecrire(L + r, h)
    for rel in ('data/catalog-fr.json', 'data/catalog-en.json'):
        ecrire(L + rel, site(lire(F + rel)))
    for rel in ('data/evaluations.json', 'data/scenarios.json', 'evaluation-method.md'):
        crlf = '\r\n' in lire(L + rel)
        t = lire(F + rel).replace('\r\n', '\n')
        ecrire(L + rel, t.replace('\n', '\r\n') if crlf else t)
    print('réinstallé :', PAGES)


if __name__ == '__main__':
    main()
