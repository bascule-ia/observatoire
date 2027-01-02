"""Étude sur les agents de prix et attribution DSO.ai, relues à la source (2/01/2027). Aucune probabilité. Idempotent."""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(ICI + '/../../..') + '/'
fait, absent, contenus = 0, [], {}
for c in json.load(open(ICI + '/corrections.json', encoding='utf-8')):
    f = R + c['fichier']
    if not os.path.exists(f):
        absent.append((c['fichier'], 'fichier')); continue
    h = contenus.get(f) or open(f, encoding='utf-8', newline='').read()
    old, new = c['old'], c['new']
    if old not in h and '\r\n' in h:
        old, new = old.replace('\n', '\r\n'), new.replace('\n', '\r\n')
    if new in h and (old in new or old not in h):
        continue
    if old not in h:
        absent.append((c['fichier'], old[:70])); continue
    contenus[f] = h.replace(old, new); fait += 1
for f, h in contenus.items():
    if f.endswith('.json'):
        json.loads(h)
    open(f, 'w', encoding='utf-8', newline='').write(h)
print(fait, 'remplacements ;', len(contenus), 'fichiers')
for a in absent:
    print('ABSENT', a)
