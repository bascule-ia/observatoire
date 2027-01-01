"""Baisse des liens document-scénario « renforce » ou « fragilise » trop forts posés le 1/01 (anciennes valeurs dans historique-liens.json). Aucune probabilité. Idempotent."""
import csv, io, json, os, re
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(ICI + '/../../..') + '/'
V = {'documente': ('documente', 'documents'), 'renforce': ('renforce', 'supports'), 'nuance': ('nuance', 'qualifies'), 'fragilise': ('fragilise', 'weakens')}
C = {(x['document'], x['scenario']): x for x in json.load(open(ICI + '/historique-liens.json', encoding='utf-8'))}
f = R + 'dist/exports-v13/documents_scenarios.csv'
src = open(f, encoding='utf-8', newline='').read()
rows = list(csv.reader(io.StringIO(src, newline=''), delimiter=';'))
n = 0
for r in rows[1:]:
    x = C.get((r[0], r[1]))
    if x and r[2] == x['ancien']:
        x.setdefault('ancienne_explication', r[3]); r[2], r[3] = x['nouveau'], x['explication']; n += 1
out = io.StringIO(newline='')
csv.writer(out, delimiter=';', lineterminator='\r\n' if '\r\n' in src else '\n').writerows(rows)
open(f, 'w', encoding='utf-8', newline='').write(out.getvalue())
K = R + 'dist/data/connaissances.json'; k = json.load(open(K, encoding='utf-8'))
for r in k['documents_scenarios']:
    x = C.get((r.get('document'), r.get('scenario')))
    if x and r.get('lien') == x['ancien']:
        r['lien'], r['explication'] = x['nouveau'], x['explication']
json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
p = 0
for (d, s), x in C.items():
    for en, rel in enumerate(('dist/scenarios/', 'dist/en/scenarios/')):
        h = R + rel + s.lower() + '.html'
        if not os.path.exists(h):
            continue
        t = open(h, encoding='utf-8', newline='').read()
        u = re.sub(r'(\(%s\)\s*: )%s( )' % (d, V[x['ancien']][en]), r'\g<1>%s\g<2>' % V[x['nouveau']][en], t)
        if u != t:
            open(h, 'w', encoding='utf-8', newline='').write(u); p += 1
json.dump(list(C.values()), open(ICI + '/historique-liens.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('liens', n, 'pages', p)
