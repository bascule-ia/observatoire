"""Conclusions du lot du 23/12 écrites comme listes Python dans documents.csv et connaissances.json : remises en texte, contenu inchangé."""
import ast, csv, io, json, os, re
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../..') + '/'


def texte(x):
    if isinstance(x, str) and re.match(r"\[['\"]", x):
        x = ast.literal_eval(x)
    return ' | '.join(x) if isinstance(x, list) else x


P = R + 'dist/exports-v13/documents.csv'
brut = open(P, encoding='utf-8', newline='').read()
lecteur = csv.DictReader(io.StringIO(brut), delimiter=';')
lignes = [dict(l, conclusions_principales=texte(l['conclusions_principales'])) for l in lecteur]
with open(P, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, lecteur.fieldnames, delimiter=';', lineterminator='\r\n' if '\r\n' in brut else '\n')
    w.writeheader(); w.writerows(lignes)
K = R + 'dist/data/connaissances.json'
k = json.load(open(K, encoding='utf-8'))
for d in k['documents']:
    d['conclusions_principales'] = texte(d.get('conclusions_principales', ''))
json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
