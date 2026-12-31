"""Corrections de fidélité du 31/12 : 8 fiches de documents.csv et connaissances.json relues à la source. Aucune probabilité ni état.
À lancer une seule fois, depuis la racine du dépôt."""
import json,csv,io
import os
P=os.path.dirname(os.path.abspath(__file__))+'/'
fix={}
for n in (1,2):
    for x in json.load(open(P+f'fidelite-{n}.json'))['ecarts']:
        if x['verdict'] in ('faux','imprécis','imprecis'): fix[x['document']]=x['texte_corrige_fr']
rows=list(csv.DictReader(open('dist/exports-v13/documents.csv',encoding='utf-8-sig'),delimiter=';'))
new={}
for r in rows:
    d=r['document']
    if d not in fix: continue
    cur=r['conclusions_principales']; seg=cur.split(' | '); f=fix[d]
    if d in ('DOC-VEI-0928','DOC-VEI-0741','DOC-VEI-0309'): n=f
    elif d=='DOC-VEI-0381':
        k="services numériques et d'IA, "; k=k if k in seg[0] else "services numériques et d’IA, "
        assert k in seg[0]; n=' | '.join([seg[0].split(k)[0]+k+f]+seg[1:])
    else:
        assert ' | ' not in f; n=' | '.join([f]+seg[1:])
    new[d]=(cur,n)
assert len(new)==len(fix)==8
for f in ('dist/exports-v13/documents.csv','dist/data/connaissances.json'):
    s=open(f,encoding='utf-8',newline='').read()
    for d,(a,b) in new.items():
        if f.endswith('csv'):
            q=lambda t:'"'+t.replace('"','""')+'"' if any(c in t for c in ';"\n\r') else t
            old=q(a); assert s.count(old)==1,(d,f,s.count(old)); s=s.replace(old,q(b))
        else:
            old=json.dumps(a,ensure_ascii=False)[1:-1]; assert s.count(old)>=1,(d,f); s=s.replace(old,json.dumps(b,ensure_ascii=False)[1:-1])
    open(f,'w',encoding='utf-8',newline='').write(s)
print('ok',len(new))
