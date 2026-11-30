import json,re,unicodedata,collections,sys
sys.path.insert(0,'.'); import analyser as an   # réutilise texte(), norm(), personnes()
L=json.load(open('analyse.json',encoding='utf-8'))
MOTS=r'ministre|president|presidente|directeur|directrice|delegue|secretaire|gouverneur|commissaire|rapporteur|rapporteure|haut|haute|chef|ceo|chief|chair|vice|defenseur|premier|general|generale|membre|depute|senateur|senatrice|maire|controleur|mediateur|procureur|batonnier|administrateur'
MOIS=r'janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre|january|february|march|april|may|june|july|august|september|october|november|december'
def date(u,t):
    m=re.search(r'/(20\d\d)/(\d\d)/(\d\d)/',u) or re.search(r'(20\d\d)-(\d\d)-(\d\d)',u)
    if m: return '%s-%s-%s (adresse)'%m.groups()
    m=re.search(r'(\d{1,2})(?:er)? (%s) (20\d\d)'%MOIS,t,re.I)
    return (m.group(0)+' (texte voisin)') if m else ''
def carte(t):
    out=[];idx=[]
    for i,ch in enumerate(t):
        for c in unicodedata.normalize('NFKD',ch):
            if unicodedata.combining(c): continue
            c=c.lower(); c=' ' if c in '-\u2010\u2011' else ("'" if c=='’' else c)
            if c.isspace():
                if out and out[-1]==' ': continue
                c=' '
            out.append(c); idx.append(i)
    return ''.join(out),idx
CA={}
for x in L:
    x['fonction_proche']=''; x['date_source']=''
    if x['personne'] and 'retrouvé' in x['resultat']:
        t=an.texte(x['url']); n,idx=CA.setdefault(x['url'],carte(t)); pn=an.norm(x['personne']); key=pn if 'complet' in x['resultat'] else ' '+pn.split(' ')[-1]
        rolew={w for w in re.findall(r'[a-z]{5,}',an.norm(x['role']+' '+x['institution'])) if w not in ('charge','chargee','francaise','national','nationale','generale','general','europeenne')}
        best=None
        for m in re.finditer(re.escape(key),n):
            w=n[max(0,m.start()-260):m.end()+260]; sc=len({r for r in rolew if r in w}); g=bool(re.search(MOTS,w))
            if best is None or (sc,g)>(best[0],best[1]): best=(sc,g,m.start())
        if best is None: continue
        sc,g,j=best; x['fonction_proche']='oui : %d mot(s) de la fonction ou de l’institution dans le passage'%sc if sc>=1 else ('titre générique seulement' if g else 'non')
        rj=idx[j] if j<len(idx) else 0; x['extrait']=t[max(0,rj-200):rj+260]; x['date_source']=date(x['url'],t[max(0,rj-600):rj+600])
json.dump(L,open('analyse2.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
D={}
for x in L: D.setdefault((x['code'],x['personne']),x)
print(len(D),collections.Counter((x['resultat'][:22],x['officielle'],x['fonction_proche'][:5],bool(x['date_source'])) for x in D.values()).most_common())
c=lambda s,n:str(s)[:n]
for x in D.values():
    if not ('complet' in x['resultat'] and x['fonction_proche'].startswith('oui')):
        print('%s|%s|%s|%s|%s|%s| %s'%(x['code'][4:],c(x['role'],38),c(x['personne'] or x['titulaire'],34),x['resultat'][:20],x['fonction_proche'][:8],re.sub(r'^https?://(www\.)?','',x['url'])[:44],c(re.sub(r'\s+',' ',x['extrait'][120:330]),150)))
