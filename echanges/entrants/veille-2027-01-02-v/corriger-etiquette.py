#!/usr/bin/env python3
"""Lot V : l'étiquette de DOC-VEI-0403 sur les pages affichait le 25/12 ; la source et la fiche disent le 5/12. Idempotent."""
import glob, os
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../..') + '/'
n = 0
for f in glob.glob(R + 'dist/scenarios/sc-*.html') + glob.glob(R + 'dist/en/scenarios/sc-*.html'):
    with open(f, encoding='utf-8', newline='') as h: t = h.read()
    m = t.split('<div class="tracking">')
    u = '<div class="tracking">'.join(x.replace('· 2026-12-25</a>', '· 2026-12-05</a>', 1) if x.startswith('<p><a href="https://lexifina.com/blog/logical-errors-in-us-law"') else x for x in m)
    if u != t:
        with open(f, 'w', encoding='utf-8', newline='') as h: h.write(u)
        n += 1
print(n, 'pages corrigées')
