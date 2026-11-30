import csv,hashlib,os,sys
R=os.path.dirname(os.path.abspath(__file__)); ok=True
def t(n,c,d=''):
    global ok; ok&=bool(c); print(('OK   ' if c else 'ECHEC')+' '+n+(' : '+str(d) if d!='' else ''))
man=[l.rstrip('\n').split('  ',1) for l in open(os.path.join(R,'MANIFESTE-SHA256.txt'),encoding='utf-8') if l.strip()]
t('M1 empreintes',all(hashlib.sha256(open(os.path.join(R,*p.split('/')),'rb').read()).hexdigest()==h for h,p in man),len(man))
b=list(csv.DictReader(open(os.path.join(R,'B-relecture','REFERENCES-OUVERTES-RESOLUES-13.csv'),encoding='utf-8'),delimiter=';'))
t('B1 13 références distinctes',len(b)==13 and len({x['référence'] for x in b})==13)
t('B2 chacune a résultat, pièce, empreinte, citation ou calcul et remarque',all(x['résultat'] and x['pièce'] and len(x['empreinte SHA-256 de la pièce'])==64 and x['citation ou calcul'] and x['remarque'] for x in b))
t('B3 toutes résolues',all(x['résultat'].startswith('résolue') and x['chiffre fidèle à la source']=='oui' for x in b))
t('B4 pertinence et attribution non déclarées examinées',all(x['pertinence pour l’événement']=='non examinée' for x in b))
print('RESULTAT :','tous les contrôles passent' if ok else 'au moins un contrôle échoue'); sys.exit(0 if ok else 1)
