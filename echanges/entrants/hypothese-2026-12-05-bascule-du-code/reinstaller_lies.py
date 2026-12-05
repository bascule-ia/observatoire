"""Réinstalle les fiches SC-111, SC-021, SC-008, SC-001 et la carte d'évaluation de SC-111 après la mise à jour du 5 décembre 2026. Idempotent.
Usage, depuis la racine de CAP, après fusion/build.py :
  python3 -I bascule-ia/echanges/entrants/hypothese-2026-12-05-bascule-du-code/reinstaller_lies.py
"""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '../hypothese-2026-12-04-usage-officieux'))
from gabarit_pages import transform, transform_en  # noqa: E402
from installer_pages_sc137 import F, L, lire, ecrire, site  # noqa: E402

PAGES = ['sc-111', 'sc-021', 'sc-008', 'sc-001']


def main():
    for en in (False, True):
        p = 'en/' if en else ''
        for s in PAGES:
            rel = p + 'scenarios/' + s + '.html'
            h = (transform_en if en else transform)(lire(F + rel), lire(L + rel), rel[:-5])
            ecrire(L + rel, h)
        r = p + 'selection.html'
        lien = '/' + p + 'scenarios/sc-111.html#evaluation'
        motif = r'<article class="assessment-card"[^>]*>(?:(?!<article).)*?' + re.escape(lien) + r'.*?</article>'
        neuf = site(re.search(motif, lire(F + r), re.S).group(0))
        h = lire(L + r)
        m = re.search(motif, h, re.S)
        ecrire(L + r, h[:m.start()] + neuf + h[m.end():])
    for rel in ('data/catalog-fr.json', 'data/catalog-en.json'):
        ecrire(L + rel, site(lire(F + rel)))
    for rel in ('data/evaluations.json', 'data/scenarios.json', 'evaluation-method.md'):
        crlf = '\r\n' in lire(L + rel)
        t = lire(F + rel).replace('\r\n', '\n')
        ecrire(L + rel, t.replace('\n', '\r\n') if crlf else t)
    print('réinstallé :', PAGES)


if __name__ == '__main__':
    main()
