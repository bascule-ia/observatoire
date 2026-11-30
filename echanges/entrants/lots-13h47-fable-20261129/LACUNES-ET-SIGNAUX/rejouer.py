import csv,hashlib,os,sys,collections
R=os.path.dirname(os.path.abspath(__file__)); ok=True
def t(n,c,d=''):
    global ok; ok&=bool(c); print(('OK   ' if c else 'ECHEC')+' '+n+(' : '+str(d) if d!='' else ''))
def L(*p): return list(csv.DictReader(open(os.path.join(R,*p),encoding='utf-8'),delimiter=';'))
man=[l.rstrip('\n').split('  ',1) for l in open(os.path.join(R,'MANIFESTE-SHA256.txt'),encoding='utf-8') if l.strip()]
t('M1 empreintes',all(hashlib.sha256(open(os.path.join(R,*p.split('/')),'rb').read()).hexdigest()==h for h,p in man),len(man))
l=L('lacunes','LES-3-LACUNES.csv'); t('L1 3 lacunes, toutes avec pièce, empreinte, passage et limite',len(l)==3 and all(x['pièce'] and len(x['empreinte SHA-256'])==64 and x['passage'] and x['limite'] for x in l))
s=L('signaux','SIGNAUX-DES-39-FICHES.csv')
t('S1 62 signaux, 39 fiches, 46 événements',(len(s),len({x['fiche'] for x in s}),len({x['événement'] for x in s}))==(62,39,46))
t('S2 chaque signal a producteur, rythme, existence et critère de hausse',all(x['producteur'] and x['rythme'] and x['existence de la publication'] and x['ce qui ferait monter (référentiel)'] for x in s))
k=collections.Counter(x['existence de la publication'] for x in s); t('S3 répartition',sorted(k.values())==[1,8,25,28],sorted(k.values()))
t('S4 41 adresses',sum(1 for x in s if x['adresse'].startswith('http'))==41)
print('RESULTAT :','tous les contrôles passent' if ok else 'au moins un contrôle échoue'); sys.exit(0 if ok else 1)
