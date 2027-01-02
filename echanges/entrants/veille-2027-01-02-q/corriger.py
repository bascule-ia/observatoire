#!/usr/bin/env python3
"""Lot Q du 2/01/2027 : cinq pages événement alignées sur les données (FR et EN) et date de DOC-VEI-1263.
Ajouts seulement : les mentions « constaté », les compléments 2026 et les liens des pages restent.
EVP-PMC2-A1 : rien à ajouter (la page a une source de plus que les données, gardée).
Date de DOC-VEI-1263 : Crossref (métadonnées déposées par l'éditeur), published-online 2025-09-29 ;
16/02/2026 est la date de la version du numéro affichée par PMC.
Anciennes valeurs : anciennes-valeurs.json. Aucune probabilité. Idempotent."""
import html, json, os, re
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(ICI + '/../../..') + '/'
def ouvrir(p): return open(R + p, encoding='utf-8', newline='').read()
def ecrire(p, t): open(R + p, 'w', encoding='utf-8', newline='').write(t)
J = []
def note(f, ancien, nouveau): J.append({'fichier': f, 'ancien': ancien, 'nouveau': nouveau})
e = lambda x: html.escape(str(x), quote=True)
H = json.loads(ouvrir('dist/explorateur-horizontal-data.json'))['ev']

# 1. Sources : codes à ajouter ou dont la limite a été complétée
CODES = {
 'EVT-RES-T2': ['REF-RES-DC-FR-DROITS', 'REF-RES-PUISS-RECH', 'REF-VEI-0279-01'],
 'EVT-POU-A1': ['REF-POU-USAGEIA-EUROSTAT-TOTAL-2025', 'E1381', 'REF-VEI-0229-01',
                'REF-POU-DNR-CHATBOTS-INFO-FR-2026', 'REF-POU-DNR-CHATBOTS-INFO-MONDE-2026'],
 'EVT-POP-A1': ['REF-POP-IAG-1674-2025', 'REF-VEI-0277-01'],
 'EVT-POU-D1': ['REF-VEI-D-2026-12-05-08', 'REF-VEI-0104-01'],
}
T = json.load(open(ICI + '/traductions-en.json', encoding='utf-8'))
def en(x): return T[x] if x in T else M[x]
MEM = 'traduction/memoire-en.json'
memoire = json.loads(ouvrir(MEM)); M = memoire['fr_en']

def sources(p, ident, trad):
    t = ouvrir(p)
    deb = t.index('<h2>Sources</h2>'); fin = t.index('</div></section>', deb)
    bloc = t[deb:fin]
    for code in CODES[ident]:
        s = next(x for x in H[ident]['src'] if x['c'] == code)
        tete = '<div class="tracking"><p>%s · %s' % (e(trad(s['o'])), e(trad(s['l'])))
        fnote = '<p class="fnote">%s · %s</p>' % (e(trad(s['n'])), e(trad(s['lim'])))
        i = bloc.find(tete)
        if i < 0:
            nouveau = tete + '</p>' + fnote + '</div>'
            bloc += nouveau; note(p, '', nouveau)
            continue
        a = bloc.index('<p class="fnote">', i); b = bloc.index('</p>', a) + 4
        if bloc[a:b] != fnote:
            note(p, bloc[a:b], fnote); bloc = bloc[:a] + fnote + bloc[b:]
    n = bloc.count('<div class="tracking">')
    bloc = re.sub(r'(<p class="fnote">)\d+( sources, )', r'\g<1>%d\2' % n, bloc, count=1)
    u = t[:deb] + bloc + t[fin:]
    if u != t: ecrire(p, u)

# 2. Grandeurs de référence manquantes
def grandeurs(p, ident, trad, langue):
    t = ouvrir(p)
    for g in H[ident]['gr']:
        if not g.get('aj'): continue
        v = str(g['v']) if langue == 'en' else str(g['v']).replace('.', ',')
        li = '<li>%s%s<b>%s</b> %s <span class="fnote">(%s)</span><span class="fnote"> · %s</span></li>' % (
            e(trad(g['g'])), ': ' if langue == 'en' else ' : ', v, e(trad(g['u'])), e(trad(g['n'])), e(trad(g['note'])))
        if e(trad(g['g'])) in t: continue
        titre = '<h3>Reference figures</h3><ul>' if langue == 'en' else '<h3>Grandeurs de référence</h3><ul>'
        i = t.index('</ul>', t.index(titre))
        t = t[:i] + li + t[i:]; note(p, '', li); ecrire(p, t)

for ident in CODES:
    n = ident.lower() + '.html'
    sources('dist/evenements/' + n, ident, lambda x: x)
    sources('dist/en/evenements/' + n, ident, en)
    grandeurs('dist/evenements/' + n, ident, lambda x: x, 'fr')
    grandeurs('dist/en/evenements/' + n, ident, en, 'en')

# 3. Date de publication de DOC-VEI-1263
D, ANC, NOUV = 'DOC-VEI-1263', '2026-02-16', '2025-09-29'
p = 'dist/exports-v13/documents.csv'; t = ouvrir(p)
m = re.search(r'(?m)^%s;[^\r\n]*' % D, t); l = m.group(0)
if ';%s;https://doi.org/' % ANC in l:
    t = t[:m.start()] + l.replace(';%s;https://doi.org/' % ANC, ';%s;https://doi.org/' % NOUV, 1) + t[m.end():]
    ecrire(p, t); note(p + ' | ' + D, ANC, NOUV)
p = 'dist/data/connaissances.json'; t = ouvrir(p)
m = re.search(r'"document":\s*"%s",\s*"titre"' % D, t); assert m
fin = t.index('}', m.start()); bloc = t[m.start():fin]
u = re.sub(r'("date_publication":\s*")%s(")' % ANC, r'\g<1>%s\2' % NOUV, bloc)
if u != bloc:
    ecrire(p, t[:m.start()] + u + t[fin:]); note(p + ' | ' + D, ANC, NOUV)

# 4. Mémoire de traduction
avant = len(M)
for fr, x in T.items(): M.setdefault(fr, x)
if len(M) != avant:
    ecrire(MEM, json.dumps(memoire, ensure_ascii=False, indent=1) + ('\n' if ouvrir(MEM).endswith('\n') else ''))

if J and not os.path.exists(ICI + '/anciennes-valeurs.json'):
    open(ICI + '/anciennes-valeurs.json', 'w', encoding='utf-8').write(json.dumps(J, ensure_ascii=False, indent=1) + '\n')
print(len(J), 'valeurs journalisées')
