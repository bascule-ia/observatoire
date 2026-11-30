import json,sys,re
B='/home/user/bascule_paquet/'; H=B+'continu-2026-11-29/'
D=json.load(open(H+'localisationB.json',encoding='utf-8'));L=D['loc']
sys.path.insert(0,B+'etape3-2026-11-29/methode'); import localiser as lo
use={r for e in D['e75']+D['e59'] for r in D['per'][e]}
c280=[c for c in L if c in use and L[c]['etat']=='valeur retrouvée']
def centre(x,w=150):
    t=re.sub(r'\s{2,}',' ',x['texte']); 
    for v in lo.variantes(x['valeur']):
        k=t.find(v)
        if k>=0: return t[max(0,k-w//2):k+w//2+len(v)]
    return t[:w]
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]); print(len(c280))
    for i,c in enumerate(c280[a:b],a):
        x=L[c]; print('%d %s|%s|%s %s|%s|%s|L%s o%s| %s'%(i,c[4:],x['indicateur'][:58],x['valeur'],x['unite'][:9],x['periode'][:10],x['champ'][:28],x['ligne'],x.get('occurrences'),centre(x)))
