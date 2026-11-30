import json,sys,collections,csv,re,os,unicodedata
sys.path.insert(0,'/home/user/bascule_paquet/continu-2026-11-29')
from classesA import C,LIB,MAILLON,POUVOIR
B='/home/user/bascule_paquet/'; OUT=B+'continu-2026-11-29/paquet/A-acteurs/'
REG=json.load(open(B+'etape3-2026-11-29/recu/REGISTRE-ACTEURS-DETAILLE.json',encoding='utf-8'))
APE=json.load(open(B+'etape3-2026-11-29/recu/ACTEURS-PAR-EVENEMENT.json',encoding='utf-8'))
REF=json.load(open(B+'etape3-2026-11-29/recu/REFERENCE-EVENEMENTS.json',encoding='utf-8'))['evenements']
if isinstance(REF,list): REF={e['id']:e for e in REF}
TV=list(csv.DictReader(open(B+'titulaires-2026-11-29/paquet/TITULAIRES-VERIFIES.csv',encoding='utf-8'),delimiter=';'))
PA=list(csv.DictReader(open(B+'titulaires-2026-11-29/paquet/PAR-ACTEUR-ET-PERSONNE.csv',encoding='utf-8'),delimiter=';'))
def n(s): return re.sub(r'[^a-z]','',unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower())
SANSNOM=re.compile(r'^(|—|-|non applicable.*|sans objet.*|titulaires? .*non vérifiés?.*|titulaire non vérifié.*|voir .*|aucun.*|multiples.*|non renseigné.*|n/a.*|non établi.*|non relevé.*|non vérifié.*|non nommé.*|collectif.*|à vérifier.*|fonction collective.*|repris de .*|auteurs non vérifiés.*)$',re.I)
def a_un_nom(t): return not SANSNOM.match((t or '').strip())
def pertinence(d):
    d=d or ''
    if not d.strip(): return 'page sans date relevée, consultée le 29 novembre 2026 : établit ce que la page affichait ce jour-là, non la date d’entrée en fonction'
    if '2026' in d: return 'source datée de 2026 ('+d+') : proche de la date du dossier (27 novembre 2026)'
    return 'source datée d’avant 2026 ('+d+') : établit la fonction à cette date, pas son maintien au 27 novembre 2026'
def trait(constat):
    if constat.startswith('nom et fonction') and 'source officielle' in constat: return 'nom conservé : nom et fonction retrouvés sur une source officielle'
    if constat.startswith('nom et fonction'): return 'nom conservé avec mention de la nature de la source (site de l’organisation, non officiel au sens strict)'
    return 'rôle seul : '+constat
par=collections.defaultdict(list)
for p in PA: par[p['acteur']].append(p)
tvl=collections.defaultdict(list)
for t in TV: tvl[int(t['ligne du registre'])].append(t)
# --- registre : 710 lignes
L=[]; grp=collections.Counter()
for i,r in enumerate(REG,1):
    k=C[r['code']]; t=(r.get('titulaire') or '').strip(); url=(r.get('url_source_du_nom') or '').strip()
    if not a_un_nom(t): tr='aucun nom proposé : rôle seul'; just=''; per=''
    elif i in tvl:
        cs=tvl[i]; tr=' | '.join(sorted({x['personne contrôlée']+' → '+trait(x['constat']) for x in cs})); just=' | '.join(sorted({x['adresse consultée'] for x in cs}))
        per=' | '.join(sorted({pertinence(x['date portée par la source']) for x in cs}))
    elif [p for p in par.get(r['code'],[]) if n(p['personne']) in n(t)]:
        ps=[p for p in par[r['code']] if n(p['personne']) in n(t)]
        tr=' | '.join(p['personne']+' → '+trait(p['meilleur constat'])+' (résultat répercuté depuis une autre ligne du même acteur)' for p in ps); just=' | '.join(p['adresse'] for p in ps)
        per=' | '.join(pertinence(p['date portée par la source']) for p in ps)
    else:
        f=(r.get('fichier_source_du_nom') or '').strip()
        loc='';ok=None
        for ff in [x.strip() for x in f.split(';') if x.strip()]:
            p=B+ff
            if os.path.isfile(p):
                txt=n(open(p,encoding='utf-8',errors='replace').read())
                noms=[x for x in re.split(r'[;,/]| et ',t) if len(n(x))>6]
                if any(n(re.sub(r'\(.*?\)','',x)) in txt for x in noms): ok=True; loc=ff; break
                ok=False if ok is None else ok; loc=ff
        if ok: tr='rôle seul : nom présent dans une pièce locale, sans adresse de source officielle au registre ; fonction et date non contrôlées'
        elif ok is False: tr='rôle seul : nom non retrouvé dans la pièce locale citée'
        else: tr='rôle seul : aucune adresse ni pièce locale exploitable pour ce nom'
        just=loc; per='non contrôlée'
    grp[(k,tr.split(' : ')[0] if ' → ' not in tr else 'nom(s) contrôlé(s) le 29 novembre 2026')]+=1
    pa=(r.get('personnes_affectees_non_representees') or '').strip()
    rep=('non renseigné au registre' if not pa else 'non applicable selon le registre' if re.match(r'^(non applicable|—|sans objet)',pa,re.I)
         else 'groupes cités par le registre ; l’absence de représentation ne repose sur aucune recherche jointe : formuler « représentation non établie dans les pièces »')
    L.append({'ligne du registre':i,'acteur':r['code'],'thématique ou fonction':r.get('thematique',''),'rôle':r['role'],'institution qui détient le pouvoir':r.get('institution') or '(non renseignée)',
      'classe de fonction':LIB[k],'maillon':MAILLON[k],'compétence formelle (registre)':r.get('competence_formelle') or '','levier ou décision disponible (registre)':r.get('levier_ou_decision_disponible') or '',
      'contraintes (registre)':r.get('pouvoir_reel_et_contraintes') or '','titulaire au registre':t,'traitement du nom':tr,'justificatif':just,'pertinence à la date du dossier':per,
      'personnes affectées citées (registre)':pa,'représentation':rep,'ce qui n’est pas établi (registre)':r.get('ce_qui_n_est_pas_etabli') or ''})
def ecrire(nom,rows):
    with open(OUT+nom,'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys()),delimiter=';'); w.writeheader(); w.writerows(rows)
ecrire('REGISTRE-710-LIGNES-QUALIFIEES.csv',L)
# --- par événement
RC=collections.defaultdict(list)
for x in L: RC[x['acteur']].append(x)
fiches=set(json.load(open(B+'etape3-2026-11-29/recu/FICHES-EFFECTIVEMENT-INTEGREES.json',encoding='utf-8')) if False else [])
E=[];S=[]
for ev,la in APE.items():
    th=None; ks=[]; noms=0; gard=0; seul=0; aff=[]
    r0=REF.get(ev,{})
    pops=sorted({(c.get('population_concernee') or '').strip() for c in r0.get('consequences',[]) if (c.get('population_concernee') or '').strip()})
    for a in la:
        code=a['code']; k=C[code]; ks.append(k); rs=RC[code]
        # ligne du registre de la même thématique si possible
        pref=ev.split('-')[1].lower()
        best=rs[0]
        ta=(a.get('titulaire_affiche') or a.get('titulaire') or '').strip()
        if a_un_nom(ta):
            noms+=1; ps=[p for p in par.get(code,[]) if n(p['personne']) and n(p['personne']) in n(ta)]
            if ps:
                tr=' | '.join(p['personne']+' → '+trait(p['meilleur constat']) for p in ps); just=' | '.join(p['adresse'] for p in ps); per=' | '.join(pertinence(p['date portée par la source']) for p in ps)
                if all(p['meilleur constat'].startswith('nom et fonction') for p in ps): gard+=1
                else: seul+=1
            else:
                loc=[x for x in rs if a_un_nom(x['titulaire au registre']) and n(ta)[:12] in n(x['titulaire au registre'])]
                tr=(loc[0]['traitement du nom'] if loc else 'rôle seul : nom affiché sans ligne correspondante contrôlée au registre'); just=loc[0]['justificatif'] if loc else ''; per='non contrôlée'; seul+=1
                if ' → nom conservé' in tr and 'rôle seul' not in tr: gard+=1; seul-=1
        else: tr='aucun nom affiché : rôle seul'; just=''; per=''
        if k=='F': aff.append(a['role'])
        E.append({'événement':ev,'acteur':code,'rôle':a['role'],'institution qui détient le pouvoir':best['institution qui détient le pouvoir'],'classe de fonction':LIB[k],'maillon':MAILLON[k],
          'compétence formelle (registre)':best['compétence formelle (registre)'],'levier ou décision disponible (registre)':best['levier ou décision disponible (registre)'],'contraintes (registre)':best['contraintes (registre)'],
          'nom affiché':ta,'traitement du nom':tr,'justificatif':just,'pertinence à la date du dossier':per,'lignes du registre pour ce code':len(rs)})
    kk=collections.Counter(ks); pv=[k for k in kk if k in POUVOIR]
    lac=[]
    if not pv: lac.append('aucun détenteur de pouvoir parmi les acteurs listés (seulement mesure, conseil, représentation ou personnes affectées)')
    if not (set('RJM')&set(kk)): lac.append('aucune autorité de contrôle ni voie de recours listée')
    if not aff and not pops: lac.append('personnes affectées non identifiées, ni dans les acteurs ni dans les conséquences')
    S.append({'événement':ev,'intitulé':(r0.get('titre') or r0.get('definition',{}).get('evenement') or '')[:160],'acteurs listés':len(la),
      'classes présentes':' ; '.join('%s (%d)'%(LIB[k].split(' : ')[0],v) for k,v in sorted(kk.items())),
      'détenteurs de pouvoir':len([k for k in ks if k in POUVOIR]),'mesure ou conseil (sans pouvoir de contrôle)':len([k for k in ks if k in 'SC']),
      'contrôle ou recours':len([k for k in ks if k in 'RJM']),'représentation d’intérêts':len([k for k in ks if k in 'IO']),
      'personnes affectées listées comme acteur':' | '.join(aff),'personnes affectées selon les conséquences du référentiel':' | '.join(pops)[:600],
      'noms affichés':noms,'noms conservés après contrôle':gard,'noms ramenés au rôle seul':seul,'lacune précise':' ; '.join(lac) or 'aucune relevée','état':'rôles qualifiés'})
ecrire('ACTEURS-PAR-EVENEMENT-QUALIFIES.csv',E); ecrire('SYNTHESE-PAR-EVENEMENT.csv',S)
G=[{'classe de fonction':LIB[k],'traitement du nom':t,'lignes du registre':v} for (k,t),v in sorted(grp.items())]
ecrire('REGISTRE-PAR-GROUPES.csv',G)
print(len(L),len(E),len(S))
print(collections.Counter(x['traitement du nom'].split(' : ')[0][:40] if ' → ' not in x['traitement du nom'] else 'contrôlé' for x in L))
print(collections.Counter(x['lacune précise'] for x in S))
print(sum(x['noms affichés'] for x in S),sum(x['noms conservés après contrôle'] for x in S),sum(x['noms ramenés au rôle seul'] for x in S))
print(collections.Counter(x['traitement du nom'][:60] for x in E if x['nom affiché'] and 'aucun nom' not in x['traitement du nom'] and ' → ' not in x['traitement du nom']))
print(collections.Counter(x['représentation'][:30] for x in L))
