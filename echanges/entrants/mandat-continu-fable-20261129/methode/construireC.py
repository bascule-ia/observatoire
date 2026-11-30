import json,sys,csv,collections,re
B='/home/user/bascule_paquet/'; H=B+'continu-2026-11-29/'; OUT=H+'paquet/C-probabilites/'
sys.path.insert(0,H+'notesC')
import c1,c2,c3
N={}; [N.update(m.N) for m in (c1,c2,c3)]
REF=json.load(open(B+'etape3-2026-11-29/recu/REFERENCE-EVENEMENTS.json',encoding='utf-8'))['evenements']
if isinstance(REF,list): REF={e['id']:e for e in REF}
AUD={r['evenement']:r for r in csv.DictReader(open(B+'audit-estimations-2026-11-27/TABLE-AUDIT.csv',encoding='utf-8'),delimiter=';')}
V={'D':'défendable comme jugement subjectif argumenté','F':'fragilité précise relevée : estimation à réexaminer dans un dossier distinct','A':'définition ou issue ambiguë : le constat futur peut être contesté',
   'X':'un argument porte sur un autre objet que l’événement estimé','S':'sans estimation active : constat antérieur à l’estimation'}
def ecrire(nom,rows):
    with open(OUT+nom,'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys()),delimiter=';'); w.writeheader(); w.writerows(rows)
T=[];I=[];RX=[]
for k,e in REF.items():
    D=e['definition']; A=e.get('estimation_actuelle') or {}; R=e.get('raisonnement') or {}
    pubs=[s.get('code') for s in e.get('sources') or [] if isinstance(s,dict) and str(s.get('code','')).startswith('PUB')]
    if k in N: v,f=N[k]; verdict=V[v]; lim=f or 'Aucune fragilité propre relevée à la lecture du référentiel. Limite générale : jugement subjectif ; fréquence de référence et arguments non recontrôlés dans les pièces sources.'; lect='définition, estimation, fréquence de référence, arguments et probabilité publiée rattachée lus dans le référentiel le 29 novembre 2026 ; pièces sources non rouvertes pour cet audit'
    else:
        a=AUD[k]; v='27'; verdict=a['avis']; lim=a['fragilites']; lect='audit du 27 novembre 2026, repris sans changement'
    T.append({'événement':k,'titre':e.get('titre',''),'événement réellement estimé':D.get('evenement',''),'population':D.get('population',''),'territoire':D.get('territoire',''),'fenêtre':D.get('fenetre') or D.get('echeance',''),
      'seuil':D.get('seuil',''),'centrale (%) — inchangée':A.get('centrale_pct',''),'intervalle de jugement (%) — inchangé':A.get('fourchette_de_jugement_pct',''),'confiance':A.get('confiance',''),
      'nature du jugement':'estimation subjective argumentée de l’auteur de Bascule ; ni fréquence mesurée ni probabilité calibrée','fréquence de référence citée':(R.get('frequence_de_base') or '')[:400],
      'arguments favorables (nombre)':len(R.get('pour') or []),'arguments contraires (nombre)':len(R.get('contre') or []),'signaux de révision renseignés':'oui' if R.get('signaux_de_revision') else 'non',
      'historique (nombre d’estimations)':len(e.get('historique_des_estimations') or []),'probabilités publiées rattachées':' ; '.join(pubs),'code du verdict':v,'verdict de fond':verdict,'limites et fragilité relevée':lim,'profondeur de lecture':lect})
    if v in ('F','A','X'): RX.append({'événement':k,'titre':e.get('titre',''),'valeur du référentiel (inchangée)':'%s %% %s'%(A.get('centrale_pct'),A.get('fourchette_de_jugement_pct')),'motif du réexamen':lim,
        'nature de la proposition':{'F':'réexaminer l’argumentaire ; aucune valeur nouvelle proposée ici','A':'préciser la définition dans une version 2 datée, sans transfert de la probabilité','X':'retirer ou déplacer l’argument hors objet ; valeur inchangée'}[v]})
    S=e.get('estimations_par_seuil') or []
    if S:
        ps=[s.get('centrale_pct') for s in S]; seuil=D.get('seuil','')
        excl='exclusiv' in seuil
        if excl:
            tot=sum(p for p in ps if p is not None); c='issues exclusives : somme = %d %%'%tot+(' (complète)' if tot==100 else ' (ÉCART : ne fait pas 100)')
        elif 'distinct' in seuil: c='événements distincts : ne s’additionnent pas ; aucune contrainte de somme'
        else:
            ech=all('ici' in str(x.get('seuil') or x.get('evenement')) for x in S)
            mono=all((ps[i]<=ps[i+1]) if ech else (ps[i]>=ps[i+1]) for i in range(len(ps)-1)); c=('même événement à échéances croissantes : probabilités ' if ech else 'seuils emboîtés : probabilités ')+(('croissantes' if ech else 'décroissantes')+', cohérent' if mono else 'ordre incohérent')
        note={'EVT-ORG-A2':'bornes « 45 ou plus », « 36 à 44 », « 35 ou moins » : jointives seulement si l’écart est publié en points entiers ; une valeur de 44,5 ou 35,5 ne tombe dans aucune issue',
              'EVT-VAL-A1':'bornes à deux décimales (3,00 ; 2,86–2,99 ; 2,85) : jointives si le rapport est publié à deux décimales',
              'EVT-EMP-A8':'bornes exprimées en pourcentage et en milliers : jointives ; la règle d’arrondi au millier n’est pas écrite',
              'EVT-FIN-B1':'la valeur de tête (25 %) est celle du seuil −30 %, pas du premier seuil : à dire à l’affichage',
              'EVP-PFC4-A1':'la valeur de tête (55 %) est celle du seuil 8 %, pas du premier seuil','EVP-PJ3-B1':'la valeur de tête (45 %) est celle du seuil 50, pas du premier seuil',
              'EVT-VAL-C3':'la valeur de tête (10 %) est celle du second événement','EVT-EMP-B3':'second seuil inclus dans le premier (« dont ») : 20 ≤ 45, cohérent',
              'EVT-POU-B3':'second événement inclus dans le premier : 5 ≤ 85, cohérent','EVT-EMP-B1':'même événement à deux échéances : 10 ≤ 20, cohérent',
              'EVT-VAL-T1':'la baisse nominale implique la hausse inférieure à l’inflation si l’inflation est positive : 15 ≤ 70, cohérent sous cette condition'}.get(k,'')
        for s in S: I.append({'événement':k,'type de découpage (référentiel)':seuil,'issue':s.get('seuil') or s.get('evenement'),'centrale (%) — inchangée':s.get('centrale_pct'),'contrôle':c,'remarque sur les bornes ou la valeur de tête':note})
ecrire('AUDIT-DE-FOND-216-ESTIMATIONS.csv',T); ecrire('ISSUES-ET-SEUILS-17-EVENEMENTS.csv',I); ecrire('ESTIMATIONS-A-REEXAMINER-SANS-NOUVELLE-VALEUR.csv',RX)
print(len(T),len(I),len(RX),collections.Counter(t['code du verdict'] for t in T)); print({i['événement']:i['contrôle'] for i in I if 'ÉCART' in i['contrôle'] or 'NON' in i['contrôle']})
print(collections.Counter(t['signaux de révision renseignés'] for t in T),collections.Counter(bool(t['probabilités publiées rattachées']) for t in T), sum(1 for t in T if t['arguments contraires (nombre)']==0))
