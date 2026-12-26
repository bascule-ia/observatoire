"""26/12/2026 (am) : quatre signaux « Atteint » qui portaient sur un repère intermédiaire le disent désormais, et trois
« Point de départ » dépassés sont rectifiés (EVT-POU-A1, EMP-T1, ORG-A1, POP-A1), FR et EN. Aucune probabilité,
estimation, seuil ni statut changé ; evenements.csv non touché. Idempotent. Usage : python3 -I -B <ce fichier>
"""
import glob, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
os.chdir(ICI + '/../../..')
P = json.load(open(ICI + '/donnees.json', encoding='utf-8'))['paires']
lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)
HORS = re.compile(r'exports-v11|audit-consequences|corrections-finales/|parcours/dossiers|observation-accords')
ENC = (lambda s: s, lambda s: json.dumps(s)[1:-1])
EVS = ('evt-pou-a1', 'evt-emp-t1', 'evt-org-a1', 'evt-pop-a1')

pages = [f'dist/{d}evenements/{e}.html' for d in ('', 'en/') for e in EVS]
donnees = [f for f in glob.glob('dist/**/*', recursive=True) if f.endswith(('.json', '.js')) and not HORS.search(f)]
for f in pages + donnees:
    t = n = lire(f)
    for fr, nfr, en, nen in P:
        for a, b in ((fr, nfr), (en, nen)):
            for e in ENC:
                if e(b) not in n:
                    n = n.replace(e(a), e(b))
    if n != t:
        ecrire(f, n)
        print(f)

p = 'traduction/memoire-en.json'
brut = lire(p)
M = json.loads(brut.lstrip('\ufeff'))
for k, v in list(M['fr_en'].items()):
    for fr, nfr, en, nen in P:
        if fr in k and nfr not in k and en in v:
            M['fr_en'][k.replace(fr, nfr)] = v.replace(en, nen)
if M != json.loads(brut.lstrip('\ufeff')):
    json.dump(M, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
