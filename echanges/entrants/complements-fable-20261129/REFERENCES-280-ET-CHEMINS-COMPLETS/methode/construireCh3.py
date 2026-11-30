import sys,json,csv,collections
H='/home/user/bascule_paquet/continu-2026-11-29/'; sys.path.insert(0,H+'chemins'); import p4
J=json.load(open(H+'paquet2/chemins-119/CHEMINS-119-EVENEMENTS-PROPOSES-v2.json',encoding='utf-8'))
R=json.load(open('/home/user/bascule_paquet/etape3-2026-11-29/recu/REFERENCE-EVENEMENTS.json',encoding='utf-8'))['evenements']
NAT='proposition de Fable du 29 novembre 2026, non adoptée ; jugement subjectif d’un seul estimateur, non calibré ; ni fait, ni probabilité publiée, ni intervalle statistique'
def est(c,conf,base,pour,contre,signal):
    return {'centrale_pct':c,'fourchette_de_jugement_pct':[max(5,c-15),min(95,c+15)],'confiance':conf,'date':'2026-11-29','nature':NAT,
            'raisonnement':{'frequence_de_base':base,'pour':[pour],'contre':[contre],'signaux_de_revision':[signal]}}
T=[]
for j in J:
    k=j['chemin']
    if k in p4.M:
        t,mes,qui,c,pour,contre=p4.M[k]
        j['statut_avant_completement']=j['statut']; j['statut']='événement de mesurabilité'
        j['evenement_propose']={'titre':t,'evenement':'Un organisme public, une organisation professionnelle ou une étude indépendante publie, pour la France, '+mes+'.','territoire':'France','population':'Selon la mesure publiée','seuil':'une mesure publiée, avec sa méthode',
           'echeance':'avant le 31 décembre 2028','fenetre':'du 29 novembre 2026 au 31 décembre 2028','critere_de_constat':'Publication datée, chiffrée, dont la méthode et le champ sont décrits ; un chiffre de communication sans méthode ne suffit pas. Source attendue : '+qui+'.',
           'conditions':'L’événement constate que le chemin devient mesurable ; il ne dit rien du niveau de la pratique.'}
        j['titre']=t; j['source_de_constat']='Aucune série existante : l’événement est la publication elle-même. Source attendue : '+qui+'.'
        j['relecture_editoriale']={'nature_du_lien':'mesurabilité','observation':'','reponse':'','mesure_propre_du_chemin':'non : l’événement porte sur l’existence d’une mesure'}
        j['estimation_proposee']=est(c,'faible','Les événements « une mesure publiée » du référentiel sont estimés entre 25 % et 40 % (EVP-PFC2-B1, EVP-PFC3-B1, EVP-PL2-B1, EVP-PD4-B1, EVP-PSC3-B1).',pour,contre,'Publications de : '+qui+'.')
    else:
        if k in p4.SEUILS:
            s=p4.SEUILS[k]; e=j['evenement_propose']; e['evenement']=s['e']; e['seuil']=s['s']; e['echeance']=s['ech']; e['population']=s.get('p',e['population']); j['source_de_constat']=s['src']
            j['seuil_fixe_le']='2026-11-29'; j['statut']=s['st']
            if j.get('relecture_editoriale',{}).get('nature_du_lien')=='non relue': j['relecture_editoriale']['nature_du_lien']='proxy' if s['st']=='défini' else 'mesurabilité'
        j['estimation_proposee']=est(*p4.EST[k])
    DIRECT={'f-direction-cas-5:retrait','f-finance-et-comptabilite-cas-3:delegation','f-rh-et-recrutement-cas-1:delegation','f-commercial-et-vente-cas-3:retrait','f-marketing-et-communication-cas-3:retrait','f-service-client-cas-1:retrait','f-service-client-cas-3:retrait','f-informatique-cas-2:retrait','f-juridique-cas-2:delegation','f-administration-et-secretariat-cas-1:retrait','f-administration-et-secretariat-cas-2:retrait'}
    CTX={'f-achats-cas-1:maintien','f-commercial-et-vente-cas-3:assistance','f-informatique-cas-1:delegation','f-production-et-operations-cas-4:maintien'}
    re_=j.setdefault('relecture_editoriale',{})
    if re_.get('nature_du_lien') in (None,'','non relue'):
        re_['nature_du_lien']=('cas direct : un seul cas, qui serait une occurrence du chemin sans en mesurer la fréquence' if k in DIRECT else 'contexte' if k in CTX else 'proxy'); re_['classement']='par Fable, 29 novembre 2026, non relu par un tiers'; re_['mesure_propre_du_chemin']='non'
    e=j['evenement_propose']; x=j['estimation_proposee']
    T.append({'chemin':k,'fonction':j['fonction'],'pratique':j['pratique'],'nature':j['nature'],'statut':j['statut'],'nature du lien avec le chemin':j.get('relecture_editoriale',{}).get('nature_du_lien',''),'titre':j['titre'],'événement':e['evenement'],'seuil':e['seuil'],'échéance':e['echeance'],
      'source de constat':j['source_de_constat'],'centrale proposée (%)':x['centrale_pct'],'fourchette de jugement (%)':'%d à %d'%tuple(x['fourchette_de_jugement_pct']),'confiance':x['confiance'],'ancrage':x['raisonnement']['frequence_de_base'],
      'argument favorable':x['raisonnement']['pour'][0],'argument contraire':x['raisonnement']['contre'][0],'signal de révision':x['raisonnement']['signaux_de_revision'][0],'nature de l’estimation':NAT})
json.dump(J,open(H+'paquet4/chemins-119/CHEMINS-119-COMPLETS-v3.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
with open(H+'paquet4/chemins-119/CHEMINS-119-COMPLETS-TABLE.csv','w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(T[0].keys()),delimiter=';'); w.writeheader(); w.writerows(T)
print(len(T),collections.Counter(t['statut'] for t in T),collections.Counter(t['nature du lien avec le chemin'] for t in T))
print(sum(1 for j in J if not j['evenement_propose']),len({j['evenement_propose']['evenement'] for j in J}))
print(collections.Counter(t['confiance'] for t in T),sorted(collections.Counter(t['centrale proposée (%)'] for t in T).items()))
# emboîtements
def ref(k): return R[k]['estimation_actuelle']['centrale_pct']
d={t['chemin']:t['centrale proposée (%)'] for t in T}
for a,b in (('f-service-client-cas-2:retrait','EVP-PD3-B1'),('f-informatique-cas-3:retrait','EVP-PI3-B1'),('f-achats-cas-1:delegation','EVP-PCV3-A1')): print(a,d[a],'<=',b,ref(b),d[a]<=ref(b))
print('direction-3:maintien + PD3-C1 =',d['f-direction-cas-3:maintien']+ref('EVP-PD3-C1'))
print([t['chemin'] for t in T if t['seuil']=='à fixer'])
