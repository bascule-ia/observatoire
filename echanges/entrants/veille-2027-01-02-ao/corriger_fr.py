#!/usr/bin/env python3
"""Fautes de français relevées sur les fiches (fautes-fr.json). Aucune probabilité. Idempotent."""
import html, json, os, subprocess
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(ICI + '/../../..') + '/'
fait, rates = 0, []
for x in json.load(open(ICI + '/fautes-fr.json', encoding='utf-8')):
    a0, n0, ok = x['ancien'], x['nouveau'], False
    for enc in (lambda s: s, lambda s: json.dumps(s, ensure_ascii=False)[1:-1], lambda s: s.replace('"', '""'), html.escape, lambda s: html.escape(s, False)):
        a, n = enc(a0), enc(n0)
        r = subprocess.run(['git', 'grep', '-lF', '-e', a, '--', 'dist', 'traduction'], cwd=R, capture_output=True, text=True)
        for p in r.stdout.split():
            t = open(R + p, encoding='utf-8', newline='').read()
            if a in t and not (a in n and n in t):
                open(R + p, 'w', encoding='utf-8', newline='').write(t.replace(a, n)); ok = True
    fait += ok
    if not ok: rates.append(x['document'])
print(fait, 'textes corrigés ; sans effet :', rates)
