import csv,hashlib,os,sys,collections
R=os.path.dirname(os.path.abspath(__file__)); ok=True
def t(n,c,d=''):
    global ok; ok&=bool(c); print(('OK   ' if c else 'ECHEC')+' '+n+(' : '+str(d) if d!='' else ''))
def L(p): return list(csv.DictReader(open(os.path.join(R,p),encoding='utf-8'),delimiter=';'))
man=[l.rstrip('\n').split('  ',1) for l in open(os.path.join(R,'MANIFESTE-SHA256.txt'),encoding='utf-8') if l.strip()]
t('M1 empreintes',all(hashlib.sha256(open(os.path.join(R,*p.split('/')),'rb').read()).hexdigest()==h for h,p in man),len(man))
e=L('ECARTS-RENDU-A1.csv'); k=collections.Counter(x['catégorie'] for x in e)
t('E1 51 écarts : 13 trompeurs, 33 obstacles, 5 préférences',(len(e),k['erreur trompeuse'],k['obstacle de lecture'],k['préférence'])==(51,13,33,5),dict(k))
t('E2 chaque écart a constat et proposition',all(x['constat'] and x['proposition (avant → après)'] for x in e))
t('E3 chaque erreur de fond (T4) cite le texte affiché',all(x['texte affiché'] for x in e if x['type']=='T4'))
n=L('NOMS-AFFICHES-ET-MENTION.csv'); t('N1 898 blocs d’acteurs, 426 nommés',len(n)==898 and sum(1 for x in n if not x['mention proposée'].startswith('('))==426)
t('N2 118 noms dont la source est le site de l’organisation',sum(1 for x in n if 'site de l’organisation' in x['mention proposée'])==118)
print('RESULTAT :','tous les contrôles passent' if ok else 'au moins un contrôle échoue'); sys.exit(0 if ok else 1)
