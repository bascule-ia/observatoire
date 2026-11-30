# -*- coding: utf-8 -*-
import json,re,unicodedata,collections,glob
B='/home/user/bascule_paquet/'; H=B+'opus-2026-11-29/'
def nn(s): return re.sub(r'[^0-9a-zàâäéèêëîïôöùûüç%]','',unicodedata.normalize('NFKC',str(s or '')).replace('’',"'").lower())
R=json.load(open(H+'recu/rendu/RENDU-AFFICHE.json',encoding='utf-8'))['fiches']
FI=json.load(open(B+'etape3-2026-11-29/recu/FICHES-EFFECTIVEMENT-INTEGREES.json',encoding='utf-8'))['fiches']
p=glob.glob(B+'fiches39-2026-11-29/paquet/**/FICHES-CONSOLIDEES.json',recursive=True)[0]
J=json.load(open(p,encoding='utf-8')); FC=J if isinstance(J,list) else J.get('fiches',J); FC={x['id']:x for x in (FC if isinstance(FC,list) else FC.values())}
REG={}
for r in json.load(open(B+'etape3-2026-11-29/recu/REGISTRE-ACTEURS-DETAILLE.json',encoding='utf-8')): REG.setdefault(r['code'],r['role'])
TROMP='erreur trompeuse'; OBST='obstacle de lecture'; PREF='préférence'
ECR=[];ok=collections.Counter()
def ecart(ev,fi,objet,cat,aff,tab,constat,prop):
    ECR.append({'événement':ev,'fiche':fi,'objet':objet,'catégorie':cat,'texte affiché':aff,'texte de la table':tab,'constat':constat,'proposition':prop,'table de référence':'FICHES-EFFECTIVEMENT-INTEGREES.json'})
CH=[('beneficiaires','bénéficiaires'),('penalises','personnes pénalisées'),('statut_du_benefice','statut de preuve du bénéfice'),('statut_du_prejudice','statut de preuve du préjudice'),('limites','limites'),('inconnu','inconnu'),('independance_des_sources','indépendance des sources'),('ampleur','ampleur'),('part_ia','part attribuable à l’IA'),('reversibilite','réversibilité'),('texte_pour_le_lecteur','texte pour le lecteur'),('consequence','conséquence documentée')]
for f in FI:
    for ev in f['evenements']:
        d=R[ev]['detail']; ctx=' '.join(d['contexte_corrections_fiches']); C=nn(ctx)
        reps=[r for r in d['details_replies']]
        if f['id'] not in d['fiches_consolidees']: ecart(ev,f['id'],'rattachement',TROMP,'','fiche '+f['id'],'La fiche n’est pas rattachée à cet événement dans le rendu.','Rattacher.'); continue
        for k,lab in CH:
            v=f.get(k) or ''
            if not v: continue
            if nn(v)[:70] in C: ok[lab]+=1
            else: ecart(ev,f['id'],lab,TROMP if k in ('beneficiaires','penalises','statut_du_benefice','statut_du_prejudice') else OBST,'',v,'Texte de la table absent du bloc affiché de la fiche.','Afficher le texte de la table.')
        for l in f.get('lacunes') or []:
            if nn(l)[:60] in C: ok['lacune']+=1
            else: ecart(ev,f['id'],'lacune',OBST,'',l,'Lacune de la table absente de l’affichage.','Afficher.')
        for i,a in enumerate(f['acteurs']):
            if not a['designation'].strip():
                fc=FC.get(f['id'],{}).get('acteurs') or []
                code=fc[i]['code'] if i<len(fc) and fc[i].get('role_retenu')==a['role'] else ''
                ecart(ev,f['id'],'acteur sans désignation',OBST,'%s · %s'%(a['role'],a['pouvoir'])+(' — Limite : '+a['remarque'] if a['remarque'] else ''),'(désignation vide dans la table intégrée)',
                      'L’acteur est affiché par son seul rôle (« %s »), sans dire qui il est ; sa limite est rattachée à un acteur que le lecteur ne peut pas identifier.'%a['role'],
                      ('Désignation à rétablir depuis la fiche consolidée : %s, « %s ».'%(code,REG.get(code,'?')) if code else 'Rétablir la désignation depuis la fiche consolidée.'))
            else:
                if nn(a['designation'])[:40] in C: ok['acteur désigné affiché']+=1
                else: ecart(ev,f['id'],'acteur',OBST,'',a['designation'],'Acteur de la table absent de l’affichage.','Afficher.')
        for pa in f.get('passages_ajoutes') or []:
            txt=json.dumps(pa,ensure_ascii=False); cit=pa.get('citation') or pa.get('texte') or ''
            R2=nn(' '.join(r['texte_complet'] for r in reps if r['resume'].startswith('Passages compl')))
            if nn(cit)[:60] and nn(cit)[:60] in R2: ok['passage complémentaire']+=1
            else: ecart(ev,f['id'],'passage complémentaire',OBST,'',cit[:300],'Passage ajouté absent des sections repliées.','Afficher.')
        # liens (maillons)
        for l in f.get('liens') or []:
            de=l.get('de') or ''; ve=l.get('vers') or ''; nat=l.get('nature') or ''
            if nn(de)[:30] in C and nn(ve)[:30] in C: ok['maillon']+=1
            else: ecart(ev,f['id'],'maillon',OBST,'','%s → %s (%s)'%(de,ve,nat),'Maillon de la table absent.','Afficher.')
json.dump({'ecarts':ECR,'ok':ok},open(H+'A1/_ecarts_fiches.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(ECR),collections.Counter((e['objet'],e['catégorie']) for e in ECR)); print(dict(ok))
