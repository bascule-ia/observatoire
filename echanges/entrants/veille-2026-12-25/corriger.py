"""25/12/2026 : corrections de texte et d'adresses (vérifiées à la source). Aucune probabilité touchée. Idempotent.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-25/corriger.py"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(ICI + '/corrections.json', encoding='utf-8'))
for c in C:
    for r in c['remplacements']:
        for f in c['fichiers']:
            if not os.path.exists(f):
                continue
            t = open(f, encoding='utf-8', newline='').read()
            if r['apres'] in t and r['avant'] in r['apres']:
                continue
            n = t.count(r['avant'])
            if n:
                open(f, 'w', encoding='utf-8', newline='').write(t.replace(r['avant'], r['apres']))
            print(c['id'], f, n) if n else None
