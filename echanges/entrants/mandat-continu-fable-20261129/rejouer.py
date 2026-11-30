# Contrôles rejouables : python3 -I rejouer.py (depuis le dossier extrait). Bibliothèque standard seule.
import csv,json,hashlib,os,sys,collections
R=os.path.dirname(os.path.abspath(__file__)); ok=True
def L(p): return list(csv.DictReader(open(os.path.join(R,p),encoding='utf-8'),delimiter=';'))
def t(nom,cond,detail=''):
    global ok; ok&=bool(cond); print(('OK   ' if cond else 'ECHEC')+' '+nom+(' : '+str(detail) if detail!='' else ''))
man=[l.rstrip('\n').split('  ',1) for l in open(os.path.join(R,'MANIFESTE-SHA256.txt'),encoding='utf-8') if l.strip()]
bad=[p for h,p in man if hashlib.sha256(open(os.path.join(R,p),'rb').read()).hexdigest()!=h]
t('M1 empreintes du manifeste',not bad,'%d fichiers'%len(man))
pres={os.path.relpath(os.path.join(d,f),R) for d,_,fs in os.walk(R) for f in fs if '__pycache__' not in d}-{'MANIFESTE-SHA256.txt','RESULTAT-DES-CONTROLES.txt'}
t('M2 aucun fichier hors manifeste',pres=={p for h,p in man},sorted(pres^{p for h,p in man})[:3])
E=L('A-acteurs/ACTEURS-PAR-EVENEMENT-QUALIFIES.csv'); S=L('A-acteurs/SYNTHESE-PAR-EVENEMENT.csv'); G=L('A-acteurs/REGISTRE-710-LIGNES-QUALIFIEES.csv')
t('A1 928 lignes, 220 entrées, 710 lignes de registre',(len(E),len(S),len(G))==(928,220,710))
t('A2 aucune ligne sans classe ni maillon',all(x['classe de fonction'] and x['maillon'] for x in E+G))
t('A3 aucun événement « non commencé »',all(x['état']=='rôles qualifiés' for x in S))
t('A4 chaque nom affiché a un traitement',all(x['traitement du nom'] for x in E))
t('A5 noms : affichés = conservés + rôle seul',all(int(x['noms affichés'])==int(x['noms conservés après contrôle'])+int(x['noms ramenés au rôle seul']) for x in S),sum(int(x['noms affichés']) for x in S))
t('A6 tout nom conservé a un justificatif',all(x['justificatif'] for x in E if '→ nom conservé' in x['traitement du nom']))
C=L('C-probabilites/AUDIT-DE-FOND-216-ESTIMATIONS.csv'); X=L('C-probabilites/ESTIMATIONS-A-REEXAMINER-SANS-NOUVELLE-VALEUR.csv'); I=L('C-probabilites/ISSUES-ET-SEUILS-17-EVENEMENTS.csv')
t('C1 216 estimations, toutes avec verdict et limites',len(C)==216 and all(x['verdict de fond'] and x['limites et fragilité relevée'] for x in C))
k=collections.Counter(x['code du verdict'] for x in C); t('C2 répartition des verdicts',k=={'D':166,'F':31,'A':12,'X':1,'S':1,'27':5},dict(k))
t('C3 liste à réexaminer = verdicts F, A, X',{x['événement'] for x in X}=={x['événement'] for x in C if x['code du verdict'] in 'FAX'},len(X))
t('C4 42 issues sur 17 événements',len(I)==42 and len({x['événement'] for x in I})==17)
t('C5 aucune partition exclusive en écart',not [x for x in I if 'ÉCART' in x['contrôle'] or 'incohérent' in x['contrôle']])
ref=sys.argv[1] if len(sys.argv)>1 else None
if ref:
    V=json.load(open(ref,encoding='utf-8'))['evenements']; V=V if isinstance(V,dict) else {e['id']:e for e in V}
    t('C6 valeurs centrales identiques au référentiel fourni',all(str((V[x['événement']].get('estimation_actuelle') or {}).get('centrale_pct','')).replace('None','')==x['centrale (%) — inchangée'] for x in C))
else: print('NOTE C6 non rejoué : passer le chemin de REFERENCE-EVENEMENTS.json en argument')
B=L('B-consequences/REFERENCES-LOCALISEES-134-EVENEMENTS.csv'); BE=L('B-consequences/LOCALISATION-PAR-EVENEMENT.csv')
t('B1 134 événements',len(BE)==134); d={x['référence']:x['passage retrouvé'][:3] for x in B}
t('B2 374 références distinctes, 336 retrouvées',(len(d),sum(1 for v in d.values() if v=='oui'))==(374,336))
t('B3 aucun sens déclaré vérifié',all(x['sens vérifié dans la source'].startswith('non') for x in B))
t('B4 toute ligne retrouvée porte une citation et une empreinte',all(x['citation (ligne)'] and len(x['empreinte SHA-256 de la pièce'])==64 for x in B if x['passage retrouvé'].startswith('oui')))
J=json.load(open(os.path.join(R,'chemins-119/CHEMINS-119-EVENEMENTS-PROPOSES.json'),encoding='utf-8')); src=L('recu-mandat-chemins/chemins-sans-evenement.csv') if False else list(csv.DictReader(open(os.path.join(R,'recu-mandat-chemins/chemins-sans-evenement.csv'),encoding='utf-8')))
t('H1 119 chemins, les mêmes que ceux reçus',[j['chemin'] for j in J]==[r['chemin'] for r in src])
k=collections.Counter(j['statut'] for j in J); t('H2 statuts',k=={'défini':32,'à approfondir':42,'sans indicateur honnête':45},dict(k))
t('H3 tout chemin sans événement a une raison et un indicateur manquant',all(j.get('raison') and j.get('indicateur_manquant') for j in J if j['evenement_propose'] is None))
ev=[j['evenement_propose']['evenement'] for j in J if j['evenement_propose']]; t('H4 aucun événement répété',len(ev)==len(set(ev)),len(ev))
t('H5 aucune probabilité dans les propositions',not any(k in json.dumps(j) for j in J for k in ('centrale_pct','fourchette')))
t('H6 conséquences des deux sens pour chaque chemin',all({c['sens'] for c in j['consequences']}=={'positive','négative'} for j in J))
print('RESULTAT :','tous les contrôles passent' if ok else 'au moins un contrôle échoue'); sys.exit(0 if ok else 1)
