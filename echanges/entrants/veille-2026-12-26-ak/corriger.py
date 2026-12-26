"""26/12/2026 (ak) : texte resté en français sur les pages anglaises (nombres à virgule, mentions, noms d'institutions),
relevé par la contre-relecture. Aucune donnée, probabilité, seuil ni état changé. Idempotent.
Usage : python3 -I -B <ce fichier>
"""
import glob, html, json, os, re, subprocess, sys

ICI = os.path.dirname(os.path.abspath(__file__))
os.chdir(ICI + '/../../..')
E = json.load(open(ICI + '/donnees.json', encoding='utf-8'))['entrees']
lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)
de = lambda m: [(x['fr'], x['en']) for x in E if x['methode'].startswith(m)]

p = 'traduction/memoire-en.json'
M = json.load(open(p, encoding='utf-8'))
M['annotations'].update(de('annotations'))
M['fr_en'].update(de('fr_en'))
# « 3,5 % en 2025 » gardait la virgule.
motif = {'motif': r'(\d+),(\d+) % en (\d{4})', 'modele': '⟨1⟩.⟨2⟩% in ⟨3⟩'}
if motif not in M['motifs']:
    M['motifs'].insert(0, motif)
json.dump(M, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
subprocess.run([sys.executable, '-I', '-B', 'echanges/outils/traduire_en.py', 'dist'], check=True)

for f in ['dist/en.html'] + glob.glob('dist/en/**/*.html', recursive=True):
    t = n = lire(f)
    for a, b in de('attribut'):
        for e in (html.escape, lambda s: s):
            n = n.replace('data-title="%s"' % e(a), 'data-title="%s"' % e(b))
    # Nom « Bascule IA » : inchangé en anglais.
    n = n.replace('>Bascule<b>AI</b></a>', '>Bascule<b>IA</b></a>').replace('>Bascule<span>AI</span></a>', '>Bascule<span>IA</span></a>')
    if n != t:
        ecrire(f, n)

p = 'dist/data/metiers-en.json'
t = n = lire(p)
for a, b in de('JSON'):
    for asc in (False, True):
        n = n.replace(json.dumps(a, ensure_ascii=asc)[1:-1], json.dumps(b, ensure_ascii=asc)[1:-1])
json.loads(n.lstrip('\ufeff'))
if n != t:
    ecrire(p, n)
