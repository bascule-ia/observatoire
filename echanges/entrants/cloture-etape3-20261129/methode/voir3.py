import json,sys,csv,re,glob,os
B='/home/user/bascule_paquet/'; I=B+'livrables-claude-2026-11-27-v13e/'
E=json.load(open(B+'global-2026-11-28/relais/REFERENCE-216-EVENEMENTS.json',encoding='utf-8'))['evenements']
def tab(p,k=0):
    r=list(csv.reader(open(p,encoding='utf-8'),delimiter=';')); h=r[0]; return h,{x[k]:dict(zip(h,x)) for x in r[1:]}
_,REF=tab(I+'integration/sources_references.csv'); _,PRE=tab(I+'integration/sources_precedents.csv'); _,PUB=tab(I+'integration/sources_probabilites_publiees.csv')
hs,SOC=tab(I+'donnees/preuves_socle_citees.csv')
V={}
for f in glob.glob(B+'global-2026-11-28/_travail/verif/*.json'):
    for e in json.load(open(f,encoding='utf-8')).get('evenements',[]): V[e.get('id') or e.get('evenement')]=e
c=lambda s,n: str(s or '').replace('\n',' ')[:n]
def ligne(fich,rep,val=''):
    if str(fich).endswith(('.xlsx','.xls','.pdf','.zip')): return '(tableur ou PDF : valeur non relisible en ligne)'
    cands=glob.glob(B+'preuves-v*/*/sources/'+os.path.basename(fich)) if fich else []
    if not cands: return 'PIECE INTROUVABLE '+str(fich)
    L=open(cands[0],encoding='utf-8',errors='replace').read().split('\n'); m=re.search(r'(\d+)',str(rep))
    if m and int(m.group(1))<=len(L):
        n=int(m.group(1)); return ' / '.join(x.strip() for x in L[max(0,n-2):n+1] if x.strip())[:170]
    return 'repère: '+c(rep,80)
for e in sys.argv[1:]:
    x=E[e]; D=x['definition']; A=x.get('ampleur_si_l_evenement_survient') or {}
    print('=====',e,'|',x['titre'],'|',x['parent']); print(' DEF:',c(D['evenement'],200),'| S:',c(D['seuil'],60),'| É:',c(D['echeance'],40),'| POP:',c(D.get('population'),60))
    for q in x.get('consequences') or []: print('  C',q['sens'][:3],c(q['texte'],150),'| pop:',c(q.get('population_concernee'),70))
    print(' QUI:',c(A.get('qui'),130),'| QUAND:',c(A.get('quand'),90),'| COMMENT:',c(A.get('comment'),110)); print(' PART IA:',c(x.get('part_attribuable_a_l_ia'),160),'| DUREE:',c(x.get('duree_des_effets'),80))
    codes=[]
    for g in A.get('combien') or []:
        print('  G',c(g['grandeur'],90),'=',g.get('valeur'),c(g.get('unite'),40),'|',g.get('nature'),'|',c(g.get('formule'),110),'|',c(g.get('note'),110)); codes+=re.findall(r"ref\('([^']+)'\)",str(g.get('formule')))
    txt=json.dumps(x.get('consequences'),ensure_ascii=False)+json.dumps(x.get('raisonnement'),ensure_ascii=False)
    codes+=re.findall(r'\b(E\d{2,5}|PREC-[A-Z0-9-]+)\b',json.dumps(x.get('consequences'),ensure_ascii=False))
    npub=sum(1 for s in x.get('sources') or [] if isinstance(s,dict) and str(s.get('code','')).startswith('PUB')); 
    for s in x.get('sources') or []:
        if isinstance(s,dict) and s.get('code') and len(codes)<1 and s['code'] not in codes and not s['code'].startswith('PUB'): codes.append(s['code'])
    a=x.get('estimation_actuelle') or {}; print(' EST:',a.get('centrale_pct'),a.get('fourchette_de_jugement_pct'),a.get('confiance'),'| PUB rattachées:',npub)
    for k in dict.fromkeys(codes):
        if k in REF: r=REF[k]; print('  R',k,'=',r['valeur'],c(r['unite'],30),c(r['date_ou_periode'],18),'|',c(r['population_et_champ'],50),'|',r['nature'],'|',os.path.basename(r['fichier']),r['repere_dans_le_fichier'][:20]); print('     >',ligne(r['fichier'],r['repere_dans_le_fichier']))
        elif k in PRE: r=PRE[k]; print('  P',k,c(r['precedent'],60),'|',c(r['territoire'],20),c(r['periode'],15),'|',c(r['valeur'],30),'|',r['niveau_lecture'][:20],'|',os.path.basename(r['fichier'])); print('     «',c(r['citation_exacte'],230))
        elif k in PUB: r=PUB[k]; print('  PUB',k,c(r['qui_estime'],30),'|',c(r['evenement_exact'],90),'|',r['valeur'],r['unite'][:10],'|',c(r['echeance'],15))
        elif k in SOC: r=SOC[k]; print('  E',k,' | '.join(c(v,110) for v in list(r.values())[1:6]))
        else: print('  ?',k)
    v=V.get(e,{})
    for q in v.get('ecarts') or []: print('  ÉCART-DÉL:',c(q.get('constat') if isinstance(q,dict) else q,170))
