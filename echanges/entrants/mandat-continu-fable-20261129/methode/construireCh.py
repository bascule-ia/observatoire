import sys,csv,json,collections,os
H='/home/user/bascule_paquet/continu-2026-11-29/'; sys.path.insert(0,H+'chemins')
import p1,p2,p3
P={};[P.update(m.P) for m in (p1,p2,p3)]
B='/home/user/bascule_paquet/'
RG={r['code']:r for r in json.load(open(B+'etape3-2026-11-29/recu/REFERENCES-DES-GRANDEURS.json',encoding='utf-8'))}
AC={}
for r in json.load(open(B+'etape3-2026-11-29/recu/REGISTRE-ACTEURS-DETAILLE.json',encoding='utf-8')): AC.setdefault(r['code'],r['role'])
R=list(csv.DictReader(open(H+'recuE/chemins-sans-evenement.csv',encoding='utf-8')))
ST={'D':'défini','A':'à approfondir','S':'sans indicateur honnête'}
OUT=H+'paquet/chemins-119/'; os.makedirs(OUT,exist_ok=True)
J=[];T=[]
for r in R:
    v=P[r['chemin']]; d={'chemin':r['chemin'],'fonction':r['fonction'],'pratique':r['pratique'],'nature':r['nature'],'statut':ST[v['st']],'titre':v['t']}
    if v['st']=='S':
        d['evenement_propose']=None; d['raison']=v['pq']; d['source_de_constat']='aucune source de constat identifiée'; d['indicateur_manquant']=v['manque']
    else:
        d['evenement_propose']={'titre':v['t'],'evenement':v['e'],'territoire':v.get('territoire','France'),'population':v['p'],'seuil':v['s'],'echeance':v['ech'],
            'fenetre':'du 29 novembre 2026 à l’échéance','critere_de_constat':v['c'],'conditions':'Seuil et échéance proposés par Fable le 29 novembre 2026, à relire ; aucune probabilité attachée.'}
        d['source_de_constat']=v['src']
    d['consequences']=[{'sens':'positive','texte':t,'population_concernee':p} for t,p in v['cp']]+[{'sens':'négative','texte':t,'population_concernee':p} for t,p in v['cn']]
    a=v.get('amp'); d['ampleur']={'qui':a[0],'combien':a[1],'nature':a[2]} if a else 'ampleur non établie'
    d['sources']=[{'code':c,'indicateur':RG[c]['indicateur'],'valeur':RG[c]['valeur'],'unite':RG[c]['unite'],'periode':RG[c]['date_ou_periode'],'territoire':RG[c]['territoire'],'organisme':RG[c]['organisme'],'nature':RG[c]['nature'],'limite':RG[c].get('limite','')} for c in v['refs']]
    d['acteurs']=[{'code':c,'role':AC[c]} for c in v['act']]; d['acteurs_manquants']='non recherchés au-delà des codes existants'
    d['evenements_transversaux_de_la_pratique']=r['evenements_transversaux']; d['scenarios_rattaches_non_audites']=r['scenarios_rattaches']
    d['note']=v.get('n',''); d['profondeur_de_lecture']='définition rédigée à partir des fiches du registre des références (indicateur, valeur, champ, limite) ; pièces sources non rouvertes, sauf mention'
    J.append(d)
    e=d['evenement_propose'] or {}
    T.append({'chemin':r['chemin'],'fonction':r['fonction'],'pratique':r['pratique'],'nature':r['nature'],'statut':d['statut'],'titre':v['t'],'événement':e.get('evenement',''),'territoire':e.get('territoire',''),'population':e.get('population',''),'seuil':e.get('seuil',''),'échéance':e.get('echeance',''),
              'source de constat':d['source_de_constat'],'raison si sans événement':d.get('raison',''),'indicateur manquant':d.get('indicateur_manquant',''),'références':' ; '.join(v['refs']),'acteurs':' ; '.join(v['act']),'note':v.get('n','')})
json.dump(J,open(OUT+'CHEMINS-119-EVENEMENTS-PROPOSES.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
def ecrire(nom,rows):
    with open(OUT+nom,'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys()),delimiter=';'); w.writeheader(); w.writerows(rows)
ecrire('CHEMINS-119-TABLE.csv',T)
c=collections.defaultdict(collections.Counter)
for t in T: c[t['fonction']][t['statut']]+=1
av=[{'fonction':f,'chemins':sum(x.values()),'défini':x['défini'],'à approfondir':x['à approfondir'],'sans indicateur honnête':x['sans indicateur honnête'],'estimation (étape 2)':'non commencée : attend la relecture des définitions'} for f,x in c.items()]
av.append({'fonction':'TOTAL','chemins':len(T),'défini':sum(a['défini'] for a in av),'à approfondir':sum(a['à approfondir'] for a in av),'sans indicateur honnête':sum(a['sans indicateur honnête'] for a in av),'estimation (étape 2)':'non commencée'})
ecrire('AVANCEMENT-PAR-FONCTION.csv',av)
for a in av: print(a['fonction'][:30],a['chemins'],a['défini'],a['à approfondir'],a['sans indicateur honnête'])
# unicité : aucun événement répété ; aucun transversal repris
ev=[t['événement'] for t in T if t['événement']]; print('doublons',len(ev)-len(set(ev)))
print('seuil à fixer',sum(1 for t in T if t['seuil']=='à fixer'))
