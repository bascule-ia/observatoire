"""Liens document-événement trop forts ramenés à « contexte », un retrait (anciennes valeurs dans historique-liens.json),
libellés français restés sur des pages anglaises de scénarios. Aucune probabilité. Idempotent. Usage : python3 -I -B <ce fichier>"""
import csv, io, json, os
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(ICI + '/../../..') + '/'
H = json.load(open(ICI + '/historique-liens.json', encoding='utf-8'))
C = {(x['document'], x['evenement']): x for x in H}
EXP = R + 'dist/exports-v13/'
f = EXP + 'documents_evenements.csv'
src = open(f, encoding='utf-8', newline='').read()
rows = list(csv.reader(io.StringIO(src, newline=''), delimiter=';'))
garde, n, ret = [rows[0]], 0, 0
for r in rows[1:]:
    x = C.get((r[0], r[1]))
    if x and r[2] == x['ancien']:
        if x['action'] == 'retirer':
            x['ligne_retiree'] = r; ret += 1; continue
        r[2] = x['nouveau']; n += 1
    garde.append(r)
out = io.StringIO(newline='')
csv.writer(out, delimiter=';', lineterminator='\r\n' if '\r\n' in src else '\n').writerows(garde)
open(f, 'w', encoding='utf-8', newline='').write(out.getvalue())
K = R + 'dist/data/connaissances.json'; k = json.load(open(K, encoding='utf-8'))
L = []
for r in k['documents_evenements']:
    x = C.get((r.get('document'), r.get('evenement')))
    if x and r.get('lien') == x['ancien']:
        if x['action'] == 'retirer':
            continue
        r['lien'] = x['nouveau']
    L.append(r)
k['documents_evenements'] = L
json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if ret:
    total = len(garde) - 1
    m = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
    m['documents_evenements.csv']['lignes'] = total
    json.dump(m, open(EXP + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    dico = list(csv.reader(open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8', newline=''), delimiter=';'))
    for l in dico[1:]:
        if l and l[0] == 'documents_evenements.csv' and len(l) > 4:
            l[4] = str(total)
    with open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', 'w', encoding='utf-8', newline='') as g:
        csv.writer(g, delimiter=';', lineterminator='\r\n').writerows(dico)
p = 0
for x in json.load(open(ICI + '/textes-en.json', encoding='utf-8')):
    assert x['fichier'].startswith('dist/en/scenarios/')
    t = open(R + x['fichier'], encoding='utf-8', newline='').read()
    if x['texte_fr'] in t:
        open(R + x['fichier'], 'w', encoding='utf-8', newline='').write(t.replace(x['texte_fr'], x['traduction_en_proposee'])); p += 1
if n or ret:
    json.dump(H, open(ICI + '/historique-liens.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('types', n, 'retraits', ret, 'textes', p)
