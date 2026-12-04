"""Réinstalle la fiche SC-137 et sa carte d'évaluation après correction (4 décembre 2026). Idempotent.
Usage, depuis la racine de CAP, après docs/pro/bascule-ia/fusion/build.py :
  python3 -I bascule-ia/echanges/entrants/hypothese-2026-12-04-usage-officieux/reinstaller_sc137.py
"""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from gabarit_pages import transform, transform_en  # noqa: E402
from installer_pages_sc137 import F, L, lire, ecrire, site  # noqa: E402


def main():
    for en in (False, True):
        p = 'en/' if en else ''
        rel = p + 'scenarios/sc-137.html'
        h = (transform_en if en else transform)(lire(F + rel), lire(L + p + 'scenarios/sc-107.html'), rel[:-5])
        h = h.replace('Évaluation du dossier · 25 novembre 2026', 'Évaluation du dossier · 4 décembre 2026', 1)
        h = h.replace('Dossier assessment · 25 November 2026', 'Dossier assessment · 4 December 2026', 1)
        ecrire(L + rel, h)
        r = p + 'selection.html'
        lien = '/' + p + 'scenarios/sc-137.html#evaluation'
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
    print('SC-137 réinstallé')


if __name__ == '__main__':
    main()
