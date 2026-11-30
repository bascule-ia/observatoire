import csv,json,re,collections
H='/home/user/bascule_paquet/opus-2026-11-29/'
C=json.load(open(H+'A3/travail/_controle.json',encoding='utf-8'))
E={e['id']:e for e in json.load(open(H+'A3/travail/entrees.json',encoding='utf-8'))}
PASSE=re.compile(r'(?i)par nature pass|fonction historique|close|clôtur|à présenter au passé|rapporteu|auteur|alors sénat')
def finale(o):
    v=o['_verdict']; d=o.get('date de la source','').strip(); rem=o.get('remarque','')+' '+o.get('fonction vérifiée','')
    if v=='en fonction : source officielle datée récente':
        return 'garder le nom', 'source officielle datée (%s)'%d
    if v=='en fonction : site de l’organisation daté':
        return 'garder le nom avec mention de la source', 'site de l’organisation, daté (%s) : non officiel au sens strict'%d
    if v=='en fonction : source officielle datée ancienne':
        if PASSE.search(rem): return 'garder le nom au passé, avec la date de la source', 'fonction par nature passée (rapport, commission close) ; source officielle du %s'%d
        return 'rôle seul', 'dernière source officielle datée : %s (avant le 1er juin 2026) ; maintien en fonction non établi'%d
    if v=='affiché sans date':
        return 'rôle seul', 'nom affiché sans date sur la page consultée le 29/11/2026 : pas de source officielle datée'
    if v=='plus en fonction':
        if 'successeur' in o.get('proposition','') :
            return 'rôle seul ; successeur proposé (voir remarque et source)', 'n’occupe plus la fonction ; successeur attesté par une source officielle datée selon le relecteur'
        if PASSE.search(rem): return 'garder le nom au passé, avec la date de la source', 'rôle passé exact à sa date ; n’occupe plus le mandat'
        return 'rôle seul', 'n’occupe plus la fonction ; aucun successeur attesté'
    return 'rôle seul', 'verdict non reconnu'
HARM={('N120','Bret Taylor'):('garder le nom avec mention de la source','harmonisé avec N062 : page de l’organisation datée du 2026-09-09 (même fonction)'),
      ('N109','Vincent Strubel'):('garder le nom pour la direction de l’ANSSI ; présidence du GIP : rôle seul','harmonisé avec N062/N052 : direction de l’ANSSI attestée le 2026-06-10 (mention indirecte) ; présidence du GIP ACYMA non attestée')}
rows=[]
for o in C:
    p,r=finale(o)
    k=(o['id'],o['personne'].split('(')[0].strip())
    if k in HARM: p,r=HARM[k]
    row={k:o[k] for k in ['id','personne','fonction vérifiée','verdict','source','date de la source','nature de la source','passage exact','fichier local','sha256','proposition','remarque']}
    row['proposition du relecteur']=row.pop('proposition')
    row.update({'lot':o['_lot'].replace('resultat_','').replace('.csv',''),'passage retrouvé dans la pièce (contrôle Opus)':'oui' if o['_passage_present'] else 'non','SHA concordant (contrôle Opus)':'oui' if o['_sha_ok'] else 'non',
                'proposition finale (Opus)':p,'raison':r,'nom affiché au dossier':E[o['id']]['nom_affiche'],'rôle au dossier':E[o['id']]['role'],'traitement actuel':E[o['id']]['traitement']})
    rows.append(row)
cols=['id','nom affiché au dossier','personne','rôle au dossier','fonction vérifiée','traitement actuel','verdict','source','date de la source','nature de la source','passage exact','fichier local','sha256','passage retrouvé dans la pièce (contrôle Opus)','SHA concordant (contrôle Opus)','proposition du relecteur','proposition finale (Opus)','raison','remarque','lot']
w=csv.DictWriter(open(H+'A3/paquet/VERIFICATION-DES-TITULAIRES-172-PERSONNES.csv','w',encoding='utf-8',newline=''),fieldnames=cols,delimiter=';'); w.writeheader(); w.writerows(rows)
# par ligne du registre des acteurs
by=collections.defaultdict(list)
for r in rows: by[r['id']].append(r)
nom2id={e['nom_affiche']:i for i,e in E.items()}
A=list(csv.DictReader(open(H+'recu/acteurs/ACTEURS-PAR-EVENEMENT-QUALIFIES.csv',encoding='utf-8'),delimiter=';'))
out=[]
for a in A:
    if not a['traitement du nom'].split('→')[-1].strip().startswith('nom conservé'): continue
    i=nom2id[a['nom affiché']]; ps=by[i]
    out.append({'événement':a['événement'],'acteur':a['acteur'],'rôle':a['rôle'],'nom affiché (avant)':a['nom affiché'],'traitement (avant)':a['traitement du nom'],
        'proposition par personne (après)':' ; '.join('%s → %s'%(p['personne'],p['proposition finale (Opus)']) for p in ps),
        'sources (date)':' ; '.join('%s (%s)'%(p['source'][:150],p['date de la source']) for p in ps),'id':i})
w=csv.DictWriter(open(H+'A3/paquet/PROPOSITION-PAR-LIGNE-427.csv','w',encoding='utf-8',newline=''),fieldnames=list(out[0]),delimiter=';'); w.writeheader(); w.writerows(out)
c={'personnes':len(rows),'entrees':len(by),'lignes_registre':len(out),'verdicts':dict(collections.Counter(r['verdict'] for r in rows)),
   'verdicts_normalises':dict(collections.Counter(o['_verdict'] for o in C)),'propositions_finales':dict(collections.Counter(r['proposition finale (Opus)'] for r in rows)),
   'passages_retrouves':sum(r['passage retrouvé dans la pièce (contrôle Opus)']=='oui' for r in rows),'sha_concordants':sum(r['SHA concordant (contrôle Opus)']=='oui' for r in rows)}
json.dump(c,open(H+'A3/paquet/COMPTES-A3.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(json.dumps({k:v for k,v in c.items() if k!='verdicts'},ensure_ascii=False,indent=1))
