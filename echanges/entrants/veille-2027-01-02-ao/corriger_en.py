#!/usr/bin/env python3
"""Six traductions anglaises ramenées au sens du français (DOC-VEI-3119, 3128, 3162, 3175, 3187, 3197)
et une précision sur 3079. Aucune probabilité. Idempotent."""
import html, json, os, subprocess
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(ICI + '/../../..') + '/'
def frag(a, b):  # plus petit passage différent, avec un peu de contexte
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]: i += 1
    j = 0
    while j < min(len(a), len(b)) - i and a[-1 - j] == b[-1 - j]: j += 1
    deb = max(0, i - 40)
    return a[deb:len(a) - j + 15], b[deb:len(b) - j + 15]
P = [(x['anglais_actuel'], x['anglais_corrige']) for f in (0, 1) for x in json.load(open(ICI + '/trad-%d.json' % f, encoding='utf-8')) if x['anglais_actuel']]
P.append(('the Minister may require user control tools.', 'the Minister may require them to make control tools available to users.'))
J = []
for a, b in P:
    x, y = (a, b) if a.startswith('the Minister') else frag(a, b)
    for f, g in ((x, y), (html.escape(x), html.escape(y)), (html.escape(x, False), html.escape(y, False))):
        r = subprocess.run(['git', 'grep', '-lF', '--', f, 'dist', 'traduction'], cwd=R, capture_output=True, text=True)
        for p in r.stdout.split():
            t = open(R + p, encoding='utf-8', newline='').read(); k = t.count(f)
            if k and g not in t:
                open(R + p, 'w', encoding='utf-8', newline='').write(t.replace(f, g)); J.append({'fichier': p, 'ancien': f, 'nouveau': g})
if J: open(ICI + '/anciennes-valeurs-en.json', 'w', encoding='utf-8').write(json.dumps(J, ensure_ascii=False, indent=1) + '\n')
print(len(J), 'remplacements', len({j['ancien'][:50] for j in J}), 'textes')
