"""Trois formulations ramenées à la force de la source (DOC-VEI-1524 et 1527). Idempotent."""
import json, os, subprocess
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../..') + '/'
C = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/corrections.json', encoding='utf-8'))
fichiers = subprocess.run(['git', '-C', R, 'grep', '-lIE', 'DOC-VEI-152[47]|Code numérique|polyclinique|en usage réel|En usage réel|zakon.kg|e106556', '--', 'dist', 'referentiel', 'traduction'], capture_output=True, text=True).stdout.split()
for c in C:
    n = 0
    for f in fichiers:
        t = open(R + f, encoding='utf-8', newline='').read()
        if c['ancien'] in t:
            open(R + f, 'w', encoding='utf-8', newline='').write(t.replace(c['ancien'], c['nouveau_fr'])); n += 1
    print(c['identifiant'], n)
