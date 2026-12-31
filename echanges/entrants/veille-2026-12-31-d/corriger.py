"""Correction de fidélité : DOC-VEI-0656 et 0531 (documents.csv et connaissances.json). À lancer une seule fois, depuis la racine."""
import json,os
P=os.path.dirname(os.path.abspath(__file__))+'/'
for x in json.load(open(P+'fidelite.json',encoding='utf-8'))['ecarts']:
    a,b=x['texte_actuel'],x['texte_corrige_fr']
    for f in ('dist/exports-v13/documents.csv','dist/data/connaissances.json'):
        s=open(f,encoding='utf-8',newline='').read()
        old,new=(a.replace('"','""'),b.replace('"','""')) if f.endswith('csv') else (json.dumps(a,ensure_ascii=False)[1:-1],json.dumps(b,ensure_ascii=False)[1:-1])
        assert s.count(old)>=1,(x['document'],f); open(f,'w',encoding='utf-8',newline='').write(s.replace(old,new))
    print('ok',x['document'])
