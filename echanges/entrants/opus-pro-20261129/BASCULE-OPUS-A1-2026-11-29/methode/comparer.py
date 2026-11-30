# -*- coding: utf-8 -*-
import json,csv,re,unicodedata,collections,glob,sys
B='/home/user/bascule_paquet/'; H=B+'opus-2026-11-29/'; RC=H+'recu/'
def n(s): return re.sub(r'\s+',' ',unicodedata.normalize('NFKC',str(s or ''))).replace('’',"'").strip().lower()
def nn(s): return re.sub(r'[^0-9a-zàâäéèêëîïôöùûüç%]','',n(s))
O=json.load(open(RC+'referentiel/observatoire.json',encoding='utf-8')); E=O['evenements']
R=json.load(open(RC+'rendu/RENDU-AFFICHE.json',encoding='utf-8'))['fiches']
A=list(csv.DictReader(open(RC+'acteurs/ACTEURS-PAR-EVENEMENT-QUALIFIES.csv',encoding='utf-8'),delimiter=';'))
FI=json.load(open(B+'etape3-2026-11-29/recu/FICHES-EFFECTIVEMENT-INTEGREES.json',encoding='utf-8'))['fiches']
p=glob.glob(B+'fiches39-2026-11-29/paquet/**/FICHES-CONSOLIDEES.json',recursive=True)[0]
J=json.load(open(p,encoding='utf-8')); FC=J if isinstance(J,list) else J.get('fiches',J); FC={x['id']:x for x in (FC if isinstance(FC,list) else FC.values())}
REG={}
for r in json.load(open(B+'etape3-2026-11-29/recu/REGISTRE-ACTEURS-DETAILLE.json',encoding='utf-8')): REG.setdefault(r['code'],r['role'])
ECR=[]
def ecart(ev,fiche,objet,cat,affiche,table,constat,proposition,source):
    ECR.append({'événement':ev,'fiche':fiche,'objet':objet,'catégorie':cat,'texte affiché':affiche,'texte de la table':table,'constat':constat,'proposition':proposition,'table de référence':source})
TROMP='erreur trompeuse'; OBST='obstacle de lecture'; PREF='préférence'
fmt=lambda v: ('%g'%v).replace('.',',')
ok=collections.Counter()
for ev,x in R.items():
    d=x['detail']; full=' '.join([x['carte'],d['titre'],d['etat'],d['probabilite'],d['qui_combien_quand'],d['acteurs'],d['autres_blocs']]+d['contexte_corrections_fiches']+[r['texte_complet'] for r in d['details_replies']])
    e=E.get(ev)
    if not e: continue
    # titre
    if n(d['titre'])!=n(e['titre']): ecart(ev,'','titre',TROMP,d['titre'],e['titre'],'Titre affiché différent du référentiel.','Afficher le titre du référentiel.','observatoire.json')
    else: ok['titre']+=1
    # état
    et=n(e.get('etat'));
    if et and et not in n(d['etat']) and n(d['etat']) not in et: ecart(ev,'','état',TROMP,d['etat'],e.get('etat'),'État affiché différent.','Aligner.','observatoire.json')
    else: ok['état']+=1
    A_=e.get('estimation_actuelle') or {}
    c=A_.get('centrale_pct')
    if c is None:
        if re.search(r'^\s*\d+ ?%',d['probabilite']): ecart(ev,'','probabilité',TROMP,d['probabilite'][:200],'aucune estimation active','Une valeur est affichée en tête alors que l’événement n’a pas d’estimation active.','Ne pas afficher de pourcentage actif.','observatoire.json')
        else: ok['sans estimation']+=1
    else:
        m=re.match(r'\s*(\d+) ?%',d['probabilite']); fo=A_.get('fourchette_de_jugement_pct') or []
        if not m or int(m.group(1))!=c: ecart(ev,'','probabilité centrale',TROMP,d['probabilite'][:120],'%s %%'%c,'Valeur centrale affichée différente du référentiel.','Afficher la valeur du référentiel.','observatoire.json')
        else: ok['centrale']+=1
        if fo and not re.search(r'%d à %d ?%%'%tuple(fo),d['probabilite']): ecart(ev,'','fourchette',TROMP,re.search(r'Fourchette[^\n]*',d['probabilite']).group(0) if re.search(r'Fourchette[^\n]*',d['probabilite']) else '', '%d à %d %%'%tuple(fo),'Fourchette affichée différente.','Aligner.','observatoire.json')
        else: ok['fourchette']+=1
        cf=n(A_.get('confiance'))
        if cf and ('confiance '+cf) not in n(d['probabilite']) and ('confiance : '+cf) not in n(x['carte']): ecart(ev,'','confiance',TROMP,'', A_.get('confiance'),'Confiance du référentiel non retrouvée dans le texte affiché.','Aligner.','observatoire.json')
        else: ok['confiance']+=1
        if c is not None and not re.search(r'(^|\n)%d ?%%'%c,x['carte']): ecart(ev,'','probabilité sur la carte',TROMP,x['carte'][:200],'%s %%'%c,'La carte ne montre pas la valeur centrale du référentiel.','Aligner.','observatoire.json')
        else: ok['carte']+=1
    for s in e.get('estimations_par_seuil') or []:
        lab=s.get('seuil') or s.get('evenement'); cc=s.get('centrale_pct')
        if not re.search(re.escape(n(lab)[:25])+r'[^%]{0,80}?: '+str(cc)+' ?%',n(d['probabilite'])): ecart(ev,'','issue ou seuil',TROMP,'',('%s : %s %%'%(lab,cc)),'Issue du référentiel non retrouvée telle quelle dans l’affichage.','Vérifier l’affichage de cette issue.','observatoire.json')
        else: ok['seuil']+=1
    # conséquences
    for cq in e.get('consequences') or []:
        if nn(cq['texte'])[:80] not in nn(full): ecart(ev,'','conséquence',OBST,'',cq['texte'],'Conséquence du référentiel absente du texte affiché.','Afficher la conséquence.','observatoire.json')
        else: ok['conséquence']+=1
    # acteurs
    for a in [a for a in A if a['événement']==ev]:
        nm=a['nom affiché'].strip(); tr=a['traitement du nom']
        if tr.startswith('rôle seul') and nm and not re.match(r'(?i)(fonction collective|non applicable|titulaire)',nm):
            parts=[q.strip() for q in re.split(r'[;,(]',nm) if len(q.strip())>5][:1]
            if parts and n(parts[0]) in n(full): ecart(ev,'','titulaire',TROMP,parts[0],'rôle seul','Nom affiché alors que le traitement propose le rôle seul ('+tr[:150]+').','Retirer le nom ; afficher le rôle « '+a['rôle']+' ».','ACTEURS-PAR-EVENEMENT-QUALIFIES.csv')
            else: ok['rôle seul respecté']+=1
    k=full.count('Identité selon le dossier, vérifiée le')
    if k: ok['mention vérifiée le']+=k
    # valeurs masquées
    for pat,lab in ((r'0 ?% des accords','0 % des accords (valeur retirée)'),(r'20 millions d.euros[^.]{0,80}(assistant|enseignant)','20 millions d’euros, chiffre absent de sa pièce')):
        m=re.search(pat,full)
        if m: ecart(ev,'','valeur masquée ou infidèle',TROMP,full[max(0,m.start()-120):m.end()+80],lab,'Valeur retirée ou introuvable dans sa source, toujours affichée.','Retirer ou remplacer par la valeur sourcée.','corrections antérieures')
json.dump({'ecarts':ECR,'ok':ok},open(H+'A1/_ecarts_evenements.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(ECR),collections.Counter((e['objet'],e['catégorie']) for e in ECR)); print(dict(ok))
