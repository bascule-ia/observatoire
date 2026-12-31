"""31/12/2026 : fiche DOC-VEI-0903 périmée (loi de finances 2027 promulguée le 30/12), relue à la source. Aucune probabilité. Idempotent."""
import json, os
x = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/fidelite.json', encoding='utf-8'))[0]
a, b = x['ancien_texte'], x['nouveau_texte_fr']
for f in ('dist/exports-v13/documents.csv', 'dist/data/connaissances.json'):
    s = open(f, encoding='utf-8', newline='').read()
    old, new = (a, b) if f.endswith('csv') else (json.dumps(a, ensure_ascii=False)[1:-1], json.dumps(b, ensure_ascii=False)[1:-1])
    if old in s:
        open(f, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
p = 'traduction/memoire-en.json'
brut = open(p, encoding='utf-8', newline='').read()
m = json.loads(brut)
if m['fr_en'].get(b) != x['nouveau_texte_en']:
    m['fr_en'][b] = x['nouveau_texte_en']
    open(p, 'w', encoding='utf-8', newline='').write(json.dumps(m, ensure_ascii=False, indent=1) + ('\n' if brut.endswith('\n') else ''))
