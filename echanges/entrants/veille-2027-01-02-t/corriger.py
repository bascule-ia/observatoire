#!/usr/bin/env python3
"""Lot T du 2/01/2027.
1. Pages événement sans estimation datée (FR et EN) : retrait de « · estimation du » sans date et du « . . ».
2. EVP-PMC2-A1 : la page cite l'annonce européenne d'OpenAI (18/08/2026, relue le 2/01/2027), absente des
   données (le lot Q du 26/12 avait pris le code PUB-PMC-010, déjà attribué) : ajout sous REF-VEI-0392-01.
EVP-PD4-B1 : REF-PD-21 est volontairement écartée de l'affichage (corrections-finales-lecture.js), non ajoutée.
Anciennes valeurs : anciennes-valeurs.json. Aucune probabilité. Idempotent."""
import glob, json, os, re
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(ICI + '/../../..') + '/'
def ouvrir(p): return open(R + p, encoding='utf-8', newline='').read()
def ecrire(p, t): open(R + p, 'w', encoding='utf-8', newline='').write(t)
J = []
def note(f, a, n): J.append({'fichier': f, 'ancien': a, 'nouveau': n})

# 1. Défauts de texte
for d in ('dist/evenements/', 'dist/en/evenements/'):
    for chemin in sorted(glob.glob(R + d + '*.html')):
        p = chemin[len(R):]; t = u = ouvrir(p)
        for rx, par in ((r' · estimation du +(?=· )', ' '), (r' · estimate of +(?=· )', ' '),
                        (r'(événements de référence\)\.|reference events\)\.) \.(?=</p>)', r'\1')):
            for m in re.finditer(rx, u): note(p, m.group(0), m.expand(par))
            u = re.sub(rx, par, u)
        if u != t: ecrire(p, u)

# 2. Source OpenAI dans les données
ID, CODE = 'EVP-PMC2-A1', 'REF-VEI-0392-01'
URL = 'https://openai.com/index/chatgpt-ads-expands-across-europe/'
S = {'c': CODE, 'l': 'ChatGPT Ads expands across Europe (18/08/2026, mise à jour du 31/08)', 'o': 'OpenAI',
     'n': "déclaration de l'entreprise", 'lim': "Déclaré par l'entreprise ; 31 marchés européens, dont la France.",
     'u': URL, 'ur': 0}
p = 'dist/exports-v13/evenement_sources.csv'; t = ouvrir(p)
if ';%s;' % CODE not in t:
    fin = '\r\n' if '\r\n' in t else '\n'
    l = '%s;source du constat;%s;%s;%s;%s;"%s";%s;' % (ID, CODE, S['l'], S['o'], S['n'], S['lim'], URL)
    ecrire(p, t + ('' if t.endswith(fin) else fin) + l + fin); note(p, '', l)
for p in ('dist/explorateur-horizontal-data.json', 'dist/explorateur-horizontal-data.js', 'variantes/claude-2026-11-29/donnees.json'):
    t = ouvrir(p); i = t.index('{'); fin = t.rstrip().rstrip(';'); brut = fin[i:]
    d = json.loads(brut); src = d['ev'][ID]['src']
    if any(x['c'] == CODE for x in src): continue
    for sep in ((',', ':'), (', ', ': ')):
        ancien = json.dumps(src, ensure_ascii=False, separators=sep)
        if t.count(ancien) == 1:
            ecrire(p, t.replace(ancien, json.dumps(src + [S], ensure_ascii=False, separators=sep))); note(p + ' | ' + ID, '', S); break
    else:
        raise SystemExit('sources introuvables telles quelles : ' + p)

if J and not os.path.exists(ICI + '/anciennes-valeurs.json'):
    open(ICI + '/anciennes-valeurs.json', 'w', encoding='utf-8').write(json.dumps(J, ensure_ascii=False, indent=1) + '\n')
print(len(J), 'valeurs journalisées')
