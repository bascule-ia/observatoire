import json,sys,csv
B='/home/user/bascule_paquet/'; H=B+'continu-2026-11-29/'
sys.path.insert(0,H+'notesC'); import c1,c2,c3
N={};[N.update(m.N) for m in (c1,c2,c3)]
R=json.load(open(B+'etape3-2026-11-29/recu/REFERENCE-EVENEMENTS.json',encoding='utf-8'))['evenements']
ids=[k for k in R if k in N and N[k][0] in 'FAX']
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]); print(len(ids))
    for k in ids[a:b]:
        e=R[k]; D=e['definition']; A=e.get('estimation_actuelle') or {}; r=e.get('raisonnement') or {}
        print('## %s [%s] %s'%(k,N[k][0],N[k][1]))
        print(' DEF: %s | seuil: %s | éch: %s | crit: %s'%(D['evenement'][:230],D['seuil'][:60],D['echeance'][:40],(D.get('critere_de_constat') or '')[:130]))
        print(' EST: %s %s %s | BASE: %s'%(A.get('centrale_pct'),A.get('fourchette_de_jugement_pct'),A.get('confiance'),(r.get('frequence_de_base') or '')[:230]))
        print(' +: %s'%' | '.join(x[:110] for x in (r.get('pour') or [])[:4]))
        print(' -: %s'%' | '.join(x[:110] for x in (r.get('contre') or [])[:4]))
