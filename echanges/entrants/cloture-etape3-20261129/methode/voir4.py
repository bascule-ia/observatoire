import json,sys,re
B='/home/user/bascule_paquet/'; sys.path.insert(0,B+'etape3-2026-11-29'); import localiser as lo
L=json.load(open(B+'etape3-2026-11-29/localisation.json',encoding='utf-8')); D=json.load(open(B+'etape3-2026-11-29/refs82.json'))
EV=json.load(open(B+'etape3-2026-11-29/recu/REFERENCE-EVENEMENTS.json',encoding='utf-8')); EV=EV.get('evenements',EV)
c=lambda s,n: str(s or '').replace('\n',' ')[:n]
def centre(t,v,n=210):
    for x in lo.variantes(v):
        i=t.find(x)
        if i>=0: return ('…' if i>n//2 else '')+t[max(0,i-n//2):i+n//2]
    return t[:n]
a,b=int(sys.argv[1]),int(sys.argv[2]); vus=set()
for e in D['S'][a:b]:
    print('==',e,'|',c(EV[e]['definition']['evenement'],120))
    for k in D['per'][e]:
        r=L[k]
        if k in vus: print('  ',k,'(déjà vu)'); continue
        vus.add(k)
        print('  %s | %s = %s %s (%s) | %s | %s'%(k.replace('REF-',''),c(r['indicateur'],70),r['valeur'],c(r['unite'],22),c(r['periode'],14),c(r['champ'],45),r['fichier'][:38]))
        print('     [%s l.%s, %s occ.] %s'%(r['etat'].replace('valeur ','').replace(' dans la pièce',''),r['ligne'],r.get('occurrences',''),c(centre(re.sub(r'\s+',' ',r.get('contexte') or r['texte']),r['valeur']),215)))
