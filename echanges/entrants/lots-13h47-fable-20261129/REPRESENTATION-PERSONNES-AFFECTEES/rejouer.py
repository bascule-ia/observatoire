import csv,hashlib,os,sys,collections
R=os.path.dirname(os.path.abspath(__file__)); ok=True
def t(n,c,d=''):
    global ok; ok&=bool(c); print(('OK   ' if c else 'ECHEC')+' '+n+(' : '+str(d) if d!='' else ''))
def L(p): return list(csv.DictReader(open(os.path.join(R,p),encoding='utf-8'),delimiter=';'))
man=[l.rstrip('\n').split('  ',1) for l in open(os.path.join(R,'MANIFESTE-SHA256.txt'),encoding='utf-8') if l.strip()]
t('M1 empreintes',all(hashlib.sha256(open(os.path.join(R,*p.split('/')),'rb').read()).hexdigest()==h for h,p in man),len(man))
f=L('REPRESENTATION-PAR-FAMILLE.csv'); l=L('REPRESENTATION-PAR-LIGNE-DU-REGISTRE.csv')
t('F1 23 familles, chacune avec état et limite',len(f)==23 and all(x['état'] and x['limite'] for x in f))
t('F2 toute source citée a un passage et une empreinte',all(x['passage'] and len(x['empreinte SHA-256 de la page'])==64 for x in f if x['source officielle lue le 29 novembre 2026']),sum(1 for x in f if x['passage']))
t('F3 aucune absence affirmée sans mention de la recherche',all(('recherch' in x['limite'].lower() or 'structure' in x['limite'].lower()) for x in f if x['état'].startswith('aucune')))
t('L1 555 lignes',len(l)==555 and len({x['ligne du registre'] for x in l})==555)
k=collections.Counter(x['conclusion pour la ligne'].split(' :')[0] for x in l); t('L2 répartition',sorted(k.values())==[15,35,117,388],dict(k))
print('RESULTAT :','tous les contrôles passent' if ok else 'au moins un contrôle échoue'); sys.exit(0 if ok else 1)
