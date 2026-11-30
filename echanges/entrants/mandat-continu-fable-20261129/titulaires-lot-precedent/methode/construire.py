import json,re,collections,hashlib,os,sys,unicodedata
sys.path.insert(0,'paquet/methode'); import outils as o
L=json.load(open('analyse2.json',encoding='utf-8')); REC=json.load(open('recuperation.json'))
norm=lambda s: re.sub(r'\s+',' ',''.join(c for c in unicodedata.normalize('NFKD',s) if not unicodedata.combining(c)).lower().replace('-',' '))
LU={'ACT-FIN-BCE','ACT-FIN-BCE-MSU','ACT-FIN-CERS','ACT-FIN-AES-DORA','ACT-FIN-BOE','ACT-FIN-BRI','ACT-AMF-ACPR','ACT-ONU-PANEL','ACT-EDU-PARL-AUTEURS','ACT-RES-EDF','ACT-PARL-AUTEURS'}
FAIBLE={('ACT-DGEFP','Benjamin Maurice'),('ACT-RES-DGEC','Cédric Bourillet')}
ECH={('ACT-SEN-CFIN','Thierry Cozic'),('ACT-CFECGC','Christelle Thieffinne'),('ACT-ANSSI','Vincent Strubel'),('ACT-SAN-CNAM','Thomas Fatôme'),('ACT-AN-MI-IA','Océane Godard'),('ACT-SEN-CAS','Philippe Mouiller'),('ACT-SEN-AFFEUR-BOUCLIER','Catherine Morin-Desailly'),('ACT-SEN-RAPP-BUDGET','Marie-Claire Carrère-Gée'),('ACT-IND-UE-INDUSTRIE','Stéphane Séjourné'),('ACT-RES-ARCEP','La Raudière'),('ACT-AN-MI-IA','Jean-François Rousset'),('ACT-PARL-RAPP-DV','Michel Laugier'),('ACT-LAB-OPENAI','Bret Taylor'),('ACT-SEN-PROSP','Jean-Baptiste Blanc'),('ACT-UE-CONC','Teresa Ribera'),('ACT-SEN-COMFIN-CCI','Frédérique Espagnac'),('ACT-AN-CAE','Stéphane Travert'),('ACT-LAB-ANTHROPIC','Chris Liddell'),('ACT-OPECST','Pierre Henriet'),('ACT-RES-MIN-ENERGIE','Maud Bregeon'),('ACT-SEN-COMFIN-CCI','Claude Raynal'),('ACT-AN-MI-IA','Stéphane Viry'),('ACT-LABORIA','Yann Ferguson'),('ACT-LAB-ANTHROPIC','Dario Amodei')}
T=[]
for x in L:
    p=x['personne']
    if re.match(r'^(PPL|QE|MM?\.|Mme)\b',p or ''): continue
    sha=''
    v=REC.get(x['url'])
    if v and os.path.exists(v['fichier']): sha=hashlib.sha256(open(v['fichier'],'rb').read()).hexdigest()
    res,fp,off,loc=x['resultat'],x['fonction_proche'],x['officielle'],x['copie_locale']
    if not p: cat,prop='aucune personne nommée au registre','rien à vérifier'
    elif (x['code'],p) in FAIBLE: cat='nom retrouvé, fonction non établie dans le passage'; prop='rôle seul jusqu’à relecture du passage'
    elif 'complet' in res and (fp.startswith('oui') or x['code'] in LU):
        cat='nom et fonction retrouvés dans le même passage, '+('source officielle' if off=='oui' else 'site de l’organisation ou autre source'); prop='conserver le nom' if off=='oui' else 'conserver le nom en indiquant la nature de la source'
    elif 'complet' in res: cat='nom retrouvé, fonction non établie dans le passage'; prop='rôle seul jusqu’à relecture du passage'
    elif 'seul' in res: cat='nom de famille seul retrouvé : identification incertaine'; prop='rôle seul'
    elif 'absent' in res: cat='nom absent de la page consultée le 29 novembre 2026'+(' ; présent dans la copie locale de la pièce' if loc=='oui' else ''); prop='rôle seul jusqu’à vérification sur une autre source officielle' if loc!='oui' else 'à revérifier : la page a pu changer ou l’adresse n’est pas la bonne'
    else: cat='page non lue ('+res.split('(')[-1].rstrip(')')+')'+(' ; nom présent dans la copie locale de la pièce' if loc=='oui' else ''); prop='non vérifié dans cette session : accès refusé, page vide ou document trop volumineux'
    ex=re.sub(r'\s+',' ',x['extrait']).strip() if p and 'retrouvé' in res else ''
    lecture='extrait lu par Fable' if ((x['code'],p) in ECH or (x['code'],p) in FAIBLE or x['code'] in LU or not (fp.startswith('oui') and 'complet' in res)) and ex else ('contrôle par programme (nom et mots de la fonction à moins de 260 caractères) ; extrait joint, non relu un à un' if ex else '')
    T.append([x['ligne']+1,x['code'],x['role'],x['institution'],x['titulaire'],p,x['depuis'],x['url'],off,REC.get(x['url'],{}).get('code',''),sha,res,fp,x['date_source'],ex,loc,cat,prop,lecture,x['date_saisie']])
o.ecrire('paquet/TITULAIRES-VERIFIES.csv',['ligne du registre','acteur','rôle','institution','titulaire au registre','personne contrôlée','titulaire depuis (registre)','adresse consultée','source officielle','code de réponse','empreinte de la page reçue','nom sur la page','fonction dans le même passage','date portée par la source','extrait','nom dans la copie locale de la pièce','constat','proposition','lecture','date saisie au registre (non une vérification)'],T)
PA=collections.OrderedDict()
for t in T:
    if t[5]: PA.setdefault((t[1],t[5]),[]).append(t)
A=[]
for (c,p),ts in PA.items():
    best=sorted(ts,key=lambda t:(not t[16].startswith('nom et fonction'),t[8]!='oui'))[0]
    A.append([c,best[2],p,len(ts),best[16],best[17],best[7],best[13]])
o.ecrire('paquet/PAR-ACTEUR-ET-PERSONNE.csv',['acteur','rôle','personne','lignes du registre concernées','meilleur constat','proposition','adresse','date portée par la source'],A)
d=dict(lignes_registre=len({t[0] for t in T}),controles=len(T),couples=len(A),personnes=len({norm(a[2]) for a in A}),constats=dict(collections.Counter(a[4].split(' ;')[0] for a in A)),props=dict(collections.Counter(a[5] for a in A)),dates=sum(1 for a in A if a[7] and a[4].startswith('nom et fonction')),lus=sum(1 for t in T if t[18]=='extrait lu par Fable'),urls=len(REC),codes=dict(collections.Counter(v['code'] for v in REC.values())))
json.dump(d,open('decompte.json','w'),ensure_ascii=False,indent=1); print(json.dumps(d,ensure_ascii=False,indent=1))
