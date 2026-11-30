import csv,json,hashlib,os,sys,collections
R=os.path.dirname(os.path.abspath(__file__)); ok=True
def t(n,c,d=''):
    global ok; ok&=bool(c); print(('OK   ' if c else 'ECHEC')+' '+n+(' : '+str(d) if d!='' else ''))
man=[l.rstrip('\n').split('  ',1) for l in open(os.path.join(R,'MANIFESTE-SHA256.txt'),encoding='utf-8') if l.strip()]
t('M1 empreintes',all(hashlib.sha256(open(os.path.join(R,*p.split('/')),'rb').read()).hexdigest()==h for h,p in man),len(man))
r=list(csv.DictReader(open(os.path.join(R,'chemins-119','RELECTURE-DES-87-DEFINITIONS.csv'),encoding='utf-8'),delimiter=';'))
t('R1 87 définitions distinctes, chacune avec verdict et observation',len(r)==87 and len({x['chemin'] for x in r})==87 and all(x['verdict'] and x['observation'] for x in r))
k=collections.Counter(x['verdict'] for x in r); t('R2 répartition',sorted(k.values())==[2,3,3,5,5,11,21,37],sorted(k.values()))
t('R3 24 définitions corrigées',sum(1 for x in r if x['champs corrigés'])==24)
J=json.load(open(os.path.join(R,'chemins-119','CHEMINS-119-COMPLETS-v4.json'),encoding='utf-8'))
t('R4 119 chemins, 119 événements distincts',len(J)==119 and len({j['evenement_propose']['evenement'] for j in J})==119)
k=collections.Counter(j['statut'] for j in J); t('R5 statuts',k=={'défini':32,'à approfondir':41,'événement de mesurabilité':46},dict(k))
t('R6 aucune échéance « prochaine édition » sans date',not [j for j in J if 'prochaine édition' in j['evenement_propose']['echeance'] and '20' not in j['evenement_propose']['echeance']])
t('R7 relecture marquée non indépendante',all('non indépendante' in x['lecteur'] for x in r))
print('RESULTAT :','tous les contrôles passent' if ok else 'au moins un contrôle échoue'); sys.exit(0 if ok else 1)
