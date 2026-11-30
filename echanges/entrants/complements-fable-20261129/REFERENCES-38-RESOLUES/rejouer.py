import csv,hashlib,os,sys,collections
R=os.path.dirname(os.path.abspath(__file__)); ok=True
def t(n,c,d=''):
    global ok; ok&=bool(c); print(('OK   ' if c else 'ECHEC')+' '+n+(' : '+str(d) if d!='' else ''))
man=[l.rstrip('\n').split('  ',1) for l in open(os.path.join(R,'MANIFESTE-SHA256.txt'),encoding='utf-8') if l.strip()]
t('M1 empreintes',all(hashlib.sha256(open(os.path.join(R,*p.split('/')),'rb').read()).hexdigest()==h for h,p in man),len(man))
b=list(csv.DictReader(open(os.path.join(R,'B-relecture','REFERENCES-NON-LOCALISEES-RESOLUES-38.csv'),encoding='utf-8'),delimiter=';'))
t('B1 38 références distinctes',len(b)==38 and len({x['référence'] for x in b})==38)
t('B2 chacune a un résultat, une pièce, une empreinte et une citation ou un calcul',all(x['résultat'] and x['pièce'] and len(x['empreinte SHA-256 de la pièce'])==64 and x['citation ou calcul'] for x in b))
k=collections.Counter(x['résultat'] for x in b); t('B3 répartition',sorted(k.values())==[1,1,2,3,4,4,4,19],dict(k))
t('B4 pertinence et attribution non déclarées examinées',all(x['pertinence pour l’événement']=='non examinée' for x in b))
print('RESULTAT :','tous les contrôles passent' if ok else 'au moins un contrôle échoue'); sys.exit(0 if ok else 1)
