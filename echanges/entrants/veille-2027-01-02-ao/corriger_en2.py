#!/usr/bin/env python3
"""Relecture des traductions des lots des 1er et 2/01/2027 (ant-*.json). Aucune probabilité. Idempotent."""
import glob, html, json, os, subprocess
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(ICI + '/../../..') + '/'
m = json.load(open(R + 'traduction/memoire-en.json', encoding='utf-8'))['fr_en']
docs = {}
import csv
for r in csv.DictReader(open(R + 'dist/exports-v13/documents.csv', encoding='utf-8-sig', newline=''), delimiter=';'):
    docs[r['document']] = r['conclusions_principales']
J, rates = [], []
for f in sorted(glob.glob(ICI + '/ant-*.json')):
    for x in json.load(open(f, encoding='utf-8')):
        en = m.get(docs.get(x['document'], ''))
        if not en or en.count(x['ancien']) != 1:
            if x['nouveau'] not in (en or ''): rates.append(x['document'])
            continue
        neuf = en.replace(x['ancien'], x['nouveau'])
        ok = False
        for enc in (lambda s: s, lambda s: json.dumps(s, ensure_ascii=False)[1:-1], html.escape, lambda s: html.escape(s, False)):
            a, b = enc(en), enc(neuf)
            r = subprocess.run(['git', 'grep', '-lF', '--', a, 'dist', 'traduction'], cwd=R, capture_output=True, text=True)
            for p in r.stdout.split():
                t = open(R + p, encoding='utf-8', newline='').read()
                if a in t:
                    open(R + p, 'w', encoding='utf-8', newline='').write(t.replace(a, b)); ok = True
        (J if ok else rates).append({'document': x['document'], 'ancien': en, 'nouveau': neuf} if ok else x['document'])
        if ok: m[docs[x['document']]] = neuf
if J: open(ICI + '/anciennes-valeurs-en2.json', 'w', encoding='utf-8').write(json.dumps(J, ensure_ascii=False, indent=1) + '\n')
print(len(J), 'textes corrigés ; non appliqués :', rates)
