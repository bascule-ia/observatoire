"""26/12/2026 (ac) : pages qui présentaient comme à venir un fait déjà arrivé (passe 25k, faits relus à la source).
Sources : Localtis 3/12 (accord-cadre) ; Sénat, « La loi en clair », PLF 2027 et texte adopté n° 413 ; Sénat, dossier pjl24-033 ;
Scale RLI ; METR 20/11 ; Anthropic (system card Opus 5.6) ; OpenAI 30/11 ; CERT-In CIAD-2026-0049 ; ABE 16/12 ; Sénat r26-231 ;
Baromètre industriel (mars 2026) ; data.ameli.fr ; communiqué Action et Comptes publics du 4/12.
Chaque ajout est limité à son événement. Anciennes phrases dans donnees.json. Aucune probabilité, estimation, seuil ni état changé.
Idempotent. Usage : python3 -I -B <ce fichier>
"""
import glob, hashlib, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
os.chdir(ICI + '/../../..')
E = json.load(open(ICI + '/donnees.json', encoding='utf-8'))['ajouts']
lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)
ID = re.compile(r'"id":\s?"(EV[TP]-[A-Z0-9]+-[A-Z0-9]+)"')
HORS = re.compile(r'\.csv$|exports-v11|audit-consequences|corrections-finales/|parcours/dossiers|observation-accords')


def dans_objet(t, code, vieux, neuf):
    """Remplace la chaîne JSON seulement là où le dernier identifiant d'événement qui précède est le bon."""
    for asc in (False, True):
        a, b = json.dumps(vieux, ensure_ascii=asc), json.dumps(neuf, ensure_ascii=asc)
        morceaux = t.split(a)
        if len(morceaux) == 1:
            continue
        out = morceaux[0]
        for m in morceaux[1:]:
            ids = ID.findall(out)
            out += (b if ids and ids[-1] == code else a) + m
        t = out
    return t


for f in sorted(f for f in glob.glob('dist/**/*', recursive=True) if f.endswith(('.html', '.json', '.js')) and not HORS.search(f)):
    t = n = lire(f)
    for code, vieux, neuf, en, enneuf in E:
        page = f.endswith('/' + code.lower() + '.html')
        if page:
            a, b = (en, enneuf) if f.startswith('dist/en/') else (vieux, neuf)
            n, k = re.subn(r'(<li>(?:[^<:]{0,30}: )?)' + re.escape(a) + '</li>', lambda g: g[1] + b + '</li>', n)
            assert k == 1 or b + '</li>' in n, (f, a)
        elif not re.search(r'/ev[tp]-[^/]+\.html$', f):
            n = dans_objet(n, code, vieux, neuf)
    if n != t:
        if f.endswith('.json'):
            json.loads(n.lstrip('\ufeff'))
        ecrire(f, n)

mem = json.load(open('traduction/memoire-en.json', encoding='utf-8'))
paires = [(n, en) for _, _, n, _, en in E]
for _, o, n, _, en in E:  # formes « Ferait monter : … » déjà connues de la mémoire
    paires += [(p + n, q + en) for p, q in (('Ferait monter : ', 'Would raise it: '), ('Ferait baisser : ', 'Would lower it: ')) if p + o in mem['fr_en']]
neuf = {a: b for a, b in paires if mem['fr_en'].get(a) != b}
if neuf:
    mem['fr_en'].update(neuf)
    json.dump(mem, open('traduction/memoire-en.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

h = hashlib.sha256(open('dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
p = 'dist/data/evaluations.json'
ecrire(p, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(p)))
