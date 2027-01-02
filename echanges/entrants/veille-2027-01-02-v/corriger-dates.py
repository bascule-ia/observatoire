#!/usr/bin/env python3
"""Lot V : date et libellé de DOC-VEI-2474 et 2602, corrigés à la source. Aucune probabilité. Idempotent."""
import csv, glob, io, json, os, re
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(ICI + '/../../..') + '/'
C = []
for i in '4':
    C = json.load(open(ICI + '/corrections-%s.json' % i, encoding='utf-8'))
def lit(p):
    with open(R + p, encoding='utf-8', newline='') as f: return f.read()
def ecrit(p, t):
    with open(R + p, 'w', encoding='utf-8', newline='') as f: f.write(t)
def blocs(p, ident, paires):
    t = lit(p); m = re.split(r'(?="document": ?")', t)
    for i, x in enumerate(m):
        if re.match(r'"document": ?"%s"' % ident, x):
            for a, b in paires:
                if b not in x: x = x.replace(a, b)
            m[i] = x
    if ''.join(m) != t: ecrit(p, ''.join(m))
p = 'dist/exports-v13/documents.csv'; t = lit(p)
lignes = t.split('\n')
for i, l in enumerate(lignes):
    for c in C:
        if l.startswith(c['document'] + ';') and c['nouveau'] not in l:
            l = l.replace(c['ancien'], c['nouveau'], 1)
    lignes[i] = l
ecrit(p, '\n'.join(lignes))
for c in C:
    blocs('dist/data/connaissances.json', c['document'], [(c['ancien'], c['nouveau'])])
urls = {'sc-078': (C[0]['url'], '2026-12-31', '2026-09-07'), 'sc-055': (C[-1]['url'], '2026-12-01', '2026-12-18')}
for d in ('dist/scenarios/', 'dist/en/scenarios/'):
    for s, (url, a, b) in urls.items():
        p = d + s + '.html'; t = lit(p)
        morceaux = t.split('<div class="tracking">')
        for i, m in enumerate(morceaux):
            if 'href="%s"' % url in m:
                m = m.replace('· %s</a>' % a, '· %s</a>' % b)
                m = m.replace('58 plaintes déposées en 2026 mentionnent', '58 plaintes déposées de janvier à début septembre 2026 mentionnent')
                m = m.replace('58 complaints filed in 2026', '58 complaints filed from January to early September 2026')
                morceaux[i] = m
        u = '<div class="tracking">'.join(morceaux)
        if u != t: ecrit(p, u)
