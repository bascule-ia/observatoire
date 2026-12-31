"""31/12/2026 : fiche DOC-VEI-0903 périmée (loi de finances 2027 promulguée le 30/12) et fiches 0500 et 0516 précisées, relues à la source. Aucune probabilité. Idempotent."""
import json, os
d = os.path.dirname(os.path.abspath(__file__)) + '/'
X = [x for f in ('fidelite.json', 'fidelite-2.json') for x in json.load(open(d + f, encoding='utf-8'))]
def q(t):
    return '"' + t.replace('"', '""') + '"' if any(c in t for c in ';"\n\r') else t
for x in X:
    a, b = x['ancien_texte'], x['nouveau_texte_fr']
    for f in ('dist/exports-v13/documents.csv', 'dist/data/connaissances.json'):
        s = open(f, encoding='utf-8', newline='').read()
        old, new = (q(a), q(b)) if f.endswith('csv') else (json.dumps(a, ensure_ascii=False)[1:-1], json.dumps(b, ensure_ascii=False)[1:-1])
        if old in s and new not in s:
            open(f, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
        assert new in open(f, encoding='utf-8').read(), (x['document'], f)
p = 'traduction/memoire-en.json'
brut = open(p, encoding='utf-8', newline='').read()
m = json.loads(brut)
neuf = {x['nouveau_texte_fr']: x['nouveau_texte_en'] for x in X if m['fr_en'].get(x['nouveau_texte_fr']) != x['nouveau_texte_en']}
if neuf:
    m['fr_en'].update(neuf)
    open(p, 'w', encoding='utf-8', newline='').write(json.dumps(m, ensure_ascii=False, indent=1) + ('\n' if brut.endswith('\n') else ''))
