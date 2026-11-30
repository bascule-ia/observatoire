import json,os,re,unicodedata,glob,collections
B='/home/user/bascule_paquet/'
def n(s): return re.sub(r'[\s\-­]+','',unicodedata.normalize('NFKC',s or '').replace('’',"'").replace('«','"').replace('»','"')).lower()
A=[]
for k in range(4): A+=json.load(open('resultat_lot%d.json'%k,encoding='utf-8'))
cache={}
def txt(f):
    if f in cache: return cache[f]
    f=re.split(r'\s+\(',f)[0].strip(); p=f
    if not p.startswith('/'):
        g=glob.glob(B+'opus-2026-11-29/A5/paquet/sources/**/*',recursive=True)
        p=None
        for q in g:
            if q.endswith('.txt'):
                h=open(q,encoding='utf-8',errors='replace').read(3000)
                if f in h: p=q; break
    if p and p.endswith(('.pdf','.html','.htm')):
        t=re.sub(r'\.(pdf|html?)$','.txt',p); p=t if os.path.exists(t) else p
    cache[f]=n(open(p,encoding='utf-8',errors='replace').read()) if p and os.path.exists(p) else None
    return cache[f]
tot=ok=0; bad=[]; files=set(); manquants=[]
for a in A:
    cd=a.get('cote_a_documenter','')
    need=[('benefices_possibles','bénéfices' in cd),('risques_possibles','risques' in cd)]
    for side,nd in need:
        if nd and not a.get(side) and not a.get('cote_laisse_vide'): manquants.append((a['evenement'],side))
    items=(a.get('benefices_possibles') or [])+(a.get('risques_possibles') or [])+(a.get('statuts_des_libelles_non_relus') or [])
    for it in items:
        for s in it.get('sources') or []:
            pas=s.get('passage') or ''; f=s.get('fichier_ou_url') or ''
            if not pas.strip(): continue
            tot+=1; t=txt(f)
            fr=[x for x in re.split(r'\s*\[…\]\s*|\s*\[\.\.\.\]\s*|\s*…\s*',pas) if len(x.strip())>6]
            if t and fr and all(n(x) in t for x in fr): ok+=1; files.add(f)
            else: bad.append((a['evenement'],f[-60:],pas[:80], t is not None))
print('passages',tot,'retrouvés',ok); print('côtés manquants non traités',manquants)
for b in bad[:40]: print(b)
json.dump(sorted(files),open('_fichiers.json','w'),indent=0)
