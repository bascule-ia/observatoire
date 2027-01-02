#!/usr/bin/env python3
"""EVP-PAS2-E1 : parenthèse périmée (« avant cette estimation du 4 décembre, qui ne l'intègre pas »),
contredite par le réexamen du 26/12. Aucune probabilité. Idempotent."""
import os, re, subprocess
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../..') + '/'
MOTIFS = [(r", avant cette estimation du 4 décembre, qui ne l(?:'|’|&#x27;)intègre pas", ''),
          (r",? before this (?:4 December estimate|estimate of 4 December), which does not (?:include|take it into account|reflect it|factor it in)(?: it)?", '')]
fichiers = subprocess.check_output(['git', 'ls-files', 'dist', 'traduction'], cwd=R, text=True).split('\n')
n = 0
for p in fichiers:
    if not p.endswith(('.html', '.js', '.json', '.csv')): continue
    t = open(R + p, encoding='utf-8', newline='').read()
    if 'PAS2' not in t and 'pas2' not in p and p != 'traduction/memoire-en.json': continue
    u = t
    for a, b in MOTIFS: u = re.sub(a, b, u)
    if u != t: open(R + p, 'w', encoding='utf-8', newline='').write(u); n += 1; print(p)
print(n, 'fichiers')
