import json,csv,re,collections,unicodedata
def n(s): return re.sub(r'\s+',' ',unicodedata.normalize('NFKC',str(s or ''))).replace('’',"'").strip().lower()
R=json.load(open('/home/user/bascule_paquet/opus-2026-11-29/recu/rendu/RENDU-AFFICHE.json',encoding='utf-8'))['fiches']
A=list(csv.DictReader(open('/home/user/bascule_paquet/opus-2026-11-29/recu/acteurs/ACTEURS-PAR-EVENEMENT-QUALIFIES.csv',encoding='utf-8'),delimiter=';'))
P=[]
for ev,x in R.items():
    L=[l.strip() for l in x['detail']['acteurs'].split('\n') if l.strip()]
    for i,l in enumerate(L):
        if l.startswith('Identité selon le dossier'): P.append((ev,L[i-2],L[i-1],l))
idx=collections.defaultdict(list)
for a in A: idx[(a['événement'],n(a['rôle']))].append(a)
OUT=[]
for ev,name,role,mention in P:
    aa=idx.get((ev,n(role))); a=aa[0] if aa else None
    named=not re.match(r'(?i)(titulaire|non applicable|fonction collective|aucun|rôle seul|titulaires)',name)
    OUT.append(dict(ev=ev,name=name,role=role,mention=mention,named=named,tr=a['traitement du nom'] if a else 'NON APPARIÉ',just=a['justificatif'] if a else '',pert=a['pertinence à la date du dossier'] if a else ''))
json.dump(OUT,open('/home/user/bascule_paquet/opus-2026-11-29/A1/_acteurs_affiches.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
c=collections.Counter()
for o in OUT:
    if not o['tr']or o['tr']=='NON APPARIÉ': c['non apparié']+=1
    elif o['named'] and o['tr'].startswith('rôle seul'): c['NOM AFFICHÉ / rôle seul proposé']+=1
    elif o['named'] and 'nom conservé avec mention' in o['tr']: c['nom affiché / conservé avec mention de la nature (site de l’organisation)']+=1
    elif o['named'] and 'nom conservé' in o['tr']: c['nom affiché / conservé (source officielle)']+=1
    elif o['named']: c['nom affiché / autre traitement']+=1
    else: c['pas de nom']+=1
print(len(OUT),c)
print(collections.Counter(o['mention'][:70] for o in OUT).most_common(6))
for o in OUT:
    if o['named'] and o['tr'].startswith('rôle seul'): print('RS',o['ev'],'|',o['name'],'|',o['role'][:50],'|',o['tr'][:110])
for o in [o for o in OUT if o['tr']=='NON APPARIÉ'][:12]: print('NA',o['ev'],'|',o['name'],'|',o['role'][:80])
print(sum(1 for o in OUT if not o['named'] and 'vérifiée le 2026' in o['mention']))
