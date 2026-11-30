import csv,hashlib,os,sys,collections
R=os.path.dirname(os.path.abspath(__file__)); ok=True
def t(n,c,d=''):
    global ok; ok&=bool(c); print(('OK   ' if c else 'ECHEC')+' '+n+(' : '+str(d) if d!='' else ''))
man=[l.rstrip('\n').split('  ',1) for l in open(os.path.join(R,'MANIFESTE-SHA256.txt'),encoding='utf-8') if l.strip()]
t('M1 empreintes',all(hashlib.sha256(open(os.path.join(R,*p.split('/')),'rb').read()).hexdigest()==h for h,p in man),len(man))
r=list(csv.DictReader(open(os.path.join(R,'C-probabilites','REEXAMEN-DES-44-ESTIMATIONS.csv'),encoding='utf-8'),delimiter=';'))
t('C1 44 estimations distinctes',len(r)==44 and len({x['événement'] for x in r})==44)
t('C2 chacune a vérification, constat, conclusion et proposition',all(x['ce qui a été vérifié'] and x['constat du réexamen'] and x['conclusion'] and x['proposition (séparée, non appliquée)'] for x in r))
k=collections.Counter(x['conclusion'] for x in r); t('C3 répartition',sorted(k.values())==[1,1,5,8,8,10,11],sorted(k.values()))
t('C4 constats tous différents',len({x['constat du réexamen'] for x in r})==44)
ref=sys.argv[1] if len(sys.argv)>1 else None
if ref:
    import json
    V=json.load(open(ref,encoding='utf-8'))['evenements']
    t('C5 valeurs centrales identiques au référentiel',all(str(V[x['événement']]['estimation_actuelle']['centrale_pct'])==x['centrale (%) — inchangée'] for x in r))
else: print('NOTE C5 non rejoué : passer REFERENCE-EVENEMENTS.json en argument')
print('RESULTAT :','tous les contrôles passent' if ok else 'au moins un contrôle échoue'); sys.exit(0 if ok else 1)
