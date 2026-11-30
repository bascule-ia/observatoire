import csv,json,collections,hashlib,re,os
csv.field_size_limit(10**9)
B='/home/user/bascule_paquet/'; H=B+'continu-2026-11-29/'; OUT=H+'paquet2/D-scenarios/'
def lire(p,d=';'): return list(csv.DictReader(open(B+p,encoding='utf-8-sig'),delimiter=d))
S=lire('socle-v11/scenarios_statut.csv'); S3={r['scénario']:r for r in lire('etape3-2026-11-29/paquet/scenarios-133/SCENARIOS-133.csv')}
EX={r['scenario']:r for r in lire('livrables-claude-2026-11-27-v13d/donnees/scenarios_examines.csv')}
RP=lire('livrables-claude-2026-11-27-v13d/donnees/rattachement_pratiques_scenarios.csv'); PC=lire('livrables-claude-2026-11-27-v13d/donnees/scenarios_par_chemin.csv')
EXT={r['scenario']:r for r in lire('socle-v11/extension_scenarios.csv')}
CIT=json.load(open(H+'sc_citations.json'))
def ecrire(nom,rows):
    with open(OUT+nom,'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys()),delimiter=';'); w.writeheader(); w.writerows(rows)
urls=collections.Counter(re.sub(r'[#?].*$','',u.strip()) for s in S for u in re.split(r'\s*[;|]\s*',s['url']) if u.strip().startswith('http'))
pp=collections.defaultdict(list); pc=collections.defaultdict(list)
for r in RP: pp[r['scenario']].append(r['pratique'])
for r in PC: pc[r['scenario']].append(r['chemin'])
LECT={'A':'source d’origine lue lors d’un lot antérieur (texte intégral ou passages)','B':'parole de l’auteur ou résumé officiel seulement : le document d’origine n’a pas été lu','C':'presse ou extrait de moteur seulement : source d’origine non lue'}
T=[]
for s in S:
    k=s['scenario']; c=CIT[k]; a=s['lecture_de_la_source'][:1]; s3=S3[k]
    sha=hashlib.sha256(open(B+c['piece'],'rb').read()).hexdigest() if c['piece'] else ''
    us=[re.sub(r'[#?].*$','',u.strip()) for u in re.split(r'\s*[;|]\s*',s['url']) if u.strip().startswith('http')]
    part=[u for u in us if urls[u]>1]
    etat=LECT[a]+' ; '+c['etat']+' (contrôle par programme du 29 novembre 2026, passage non relu par moi)'
    nr='' if (pp[k] or pc[k]) else (EX[k]['motif_si_aucune'] or 'aucun motif enregistré : lacune')
    T.append({'scénario':k,'titre':s['titre'],'auteur ou document de référence':s3['référence'],'thème':s3['thème'],'nature':s['nature'],'profondeur de lecture antérieure':LECT[a],
      'adresse de la source':s['url'],'document partagé avec d’autres scénarios':' ; '.join('%s (%d scénarios)'%(u,urls[u]) for u in part),'citation au registre':s['citation_courte'],'état de la citation dans le corpus local':c['etat'],
      'pièce locale':c['piece'],'empreinte SHA-256 de la pièce':sha,'horizon ou échéance':s['echeance'],'probabilité telle que publiée':s3['probabilité telle que publiée'] or 'aucune','statut de la probabilité':s3['statut de la probabilité'],
      'état face aux données (lot antérieur)':s['etat_face_aux_donnees'],'écart avec le référentiel (lot antérieur)':s['ecart_avec_le_referentiel'],'résolution notée en session principale':s['controle_session_principale'],'mécanisme porté':s['mecanisme_porte'],
      'limite':s['limite'],'chemins thématiques reliés':' ; '.join(sorted(set(pc[k]))),'pratiques reliées':' ; '.join(sorted(set(pp[k]))),'raison de non-rattachement':nr,
      'mécanisme hors chemins existants (extension)':EXT[k]['mecanisme_nouveau'] if k in EXT else '','suivi dans la matrice':s3['matrice'],'état documentaire':etat})
ecrire('SCENARIOS-133-ETAT-DOCUMENTAIRE.csv',T)
QN={'thèse':'théorie','scénario':'hypothèse','mécanisme':'hypothèse de mécanisme','projection':'hypothèse datée','prévision datée':'hypothèse datée','mesure + extrapolation de tendance':'association mesurée, prolongée par hypothèse',"enquête d'opinion":'association (opinion)','synthèse scientifique':'association étayée par une synthèse ; causalité non examinée ici'}
QS={'lieu où il se constaterait':'association : lieu d’observation possible','la pratique en serait transformée':'hypothèse d’effet sur la pratique','la pratique le conditionne':'condition','terrain qui peut le contredire':'test possible : la pratique peut contredire le scénario'}
Lk=[]
for r in RP: Lk.append({'type':'pratique','objet':r['pratique'],'intitulé':r['titre_pratique'],'scénario':r['scenario'],'titre du scénario':r['titre_scenario'],'nature du scénario':r['nature_du_scenario'],'qualification du lien':QS[r['sens_du_lien']]+' ; '+QN.get(r['nature_du_scenario'],'hypothèse'),'causalité étayée':'non','pourquoi (lot antérieur)':r['pourquoi'],'à observer':r['a_observer'],'statut':r['statut_du_rattachement']})
for r in PC: Lk.append({'type':'chemin thématique','objet':r['chemin'],'intitulé':'','scénario':r['scenario'],'titre du scénario':r['titre'],'nature du scénario':r['nature'],'qualification du lien':QN.get(r['nature'].strip(),'hypothèse')+' ; rattachement par proximité de mécanisme','causalité étayée':'non','pourquoi (lot antérieur)':'','à observer':'','statut':'rattachement du lot antérieur, non revalidé ; état : '+r['etat_face_aux_donnees'][:200]})
ecrire('LIENS-SCENARIOS-CHEMINS-PRATIQUES.csv',Lk)
# pratiques et chemins : couverture
R=json.load(open(B+'etape3-2026-11-29/recu/REFERENCE-EVENEMENTS.json',encoding='utf-8'))
prat=sorted({r['pratique'] for r in RP}); 
ch=collections.defaultdict(set)
for r in PC: ch[r['chemin']].add(r['scenario'])
CV=[{'type':'chemin thématique','objet':c,'scénarios reliés':len(v),'liste':' ; '.join(sorted(v))} for c,v in sorted(ch.items())]
pr=collections.defaultdict(set)
for r in RP: pr[r['pratique']].add(r['scenario'])
allp=set()
import glob
for row in csv.DictReader(open(H+'recuE/chemins-sans-evenement.csv',encoding='utf-8')): allp.add(row['chemin'].split(':')[0])
for k in R['decisions_par_chemin']:
    if k.startswith('f-'): allp.add(k.split(':')[0])
for p in sorted(allp): CV.append({'type':'pratique','objet':p,'scénarios reliés':len(pr.get(p,())),'liste':' ; '.join(sorted(pr.get(p,()))) or 'aucun scénario relié : état explicite, non une lacune à combler'})
ecrire('COUVERTURE-CHEMINS-ET-PRATIQUES.csv',CV)
D=[{'document':u,'scénarios qui le partagent':n,'liste':' ; '.join(s['scenario'] for s in S if u in s['url'])} for u,n in urls.most_common() if n>1]
if D: ecrire('DOCUMENTS-PARTAGES.csv',D)
print(len(T),len(Lk),len(CV),len(D),len(allp),len(ch))
print(collections.Counter(bool(t['raison de non-rattachement']) for t in T),collections.Counter(t['raison de non-rattachement'][:50] for t in T if t['raison de non-rattachement']).most_common(6))
print(collections.Counter(l['qualification du lien'][:45] for l in Lk).most_common(12))
print(sum(1 for c in CV if c['type']=='pratique' and c['scénarios reliés']==0))
print(collections.Counter((t['profondeur de lecture antérieure'][:6],t['état de la citation dans le corpus local'][:26]) for t in T))
