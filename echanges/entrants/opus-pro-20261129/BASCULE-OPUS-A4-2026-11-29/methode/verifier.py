import csv,re,os,unicodedata,json,glob,sys
def norm(s):
    s=unicodedata.normalize('NFKC',s or '').replace('’',"'").replace(' ',' ').replace(' ',' ')
    return re.sub(r'\s+',' ',s).strip().lower()
def txtof(p):
    if not os.path.exists(p): return None
    if p.endswith('.pdf'):
        t=re.sub(r'\.pdf$','.txt',p)
        return open(t,encoding='utf-8',errors='replace').read() if os.path.exists(t) else None
    return open(p,encoding='utf-8',errors='replace').read()
B='/home/user/bascule_paquet/'
def resolve(f,r):
    if f.startswith('/') : return f
    if os.path.exists(B+f): return B+f
    for c in re.split(r'\s*;\s*',r['pièces rouvertes (chemin)']):
        c=c.strip()
        if c.endswith(os.path.basename(f)): return c if c.startswith('/') else B+c
    g=glob.glob(B+'opus-2026-11-29/A4/paquet/sources/**/'+os.path.basename(f),recursive=True) or glob.glob(B+'preuves-*/**/'+os.path.basename(f),recursive=True)+glob.glob(B+'continu-2026-11-29/**/'+os.path.basename(f),recursive=True)
    return g[0] if g else f
res=[]
for n in range(3):
    for r in csv.DictReader(open('resultat_lot%d.csv'%n,encoding='utf-8'),delimiter=';'):
        pas=r['passage exact']; pairs=re.findall(r'(/home/user/\S+?)\s*(?:\([^)]*\))?\s*:\s*«\s*(.+?)\s*»',pas,flags=re.S)
        pairs+= [(resolve(f,r),q) for f,q in re.findall(r'\[([^\]\s,]+)[^\]]*\]\s*«\s*(.+?)\s*»(?=\s*(?:;|$|\[))',pas,flags=re.S)]
        ok=0; tot=0; det=[]
        for p,q in pairs:
            tot+=1; t=txtof(p.rstrip(',;'))
            frags=[f for f in re.split(r'\s*\[…\]\s*|\s*\.\.\.\s*|\s*…\s*',q) if len(f.strip())>8]
            good = t is not None and frags and all(norm(f) in norm(t) for f in frags)
            ok+=bool(good); det.append((os.path.basename(p),bool(good), t is not None))
        res.append({'ev':r['événement'],'lot':n,'paires':tot,'retrouvees':ok,'det':det})
json.dump(res,open('_verif.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
for x in res:
    if x['retrouvees']<x['paires'] or x['paires']==0: print(x['ev'],x['lot'],x['paires'],x['retrouvees'],x['det'])
print('événements',len(res),'paires',sum(x['paires'] for x in res),'retrouvées',sum(x['retrouvees'] for x in res))
