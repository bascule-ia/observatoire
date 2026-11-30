import csv,json,hashlib,os,sys,collections
R=os.path.dirname(os.path.abspath(__file__)); ok=True
def t(n,c,d=''):
    global ok; ok&=bool(c); print(('OK   ' if c else 'ECHEC')+' '+n+(' : '+str(d) if d!='' else ''))
def L(p,d=';'): return list(csv.DictReader(open(os.path.join(R,*p.split('/')),encoding='utf-8'),delimiter=d))
man=[l.rstrip('\n').split('  ',1) for l in open(os.path.join(R,'MANIFESTE-SHA256.txt'),encoding='utf-8') if l.strip()]
t('M1 empreintes',all(hashlib.sha256(open(os.path.join(R,*p.split('/')),'rb').read()).hexdigest()==h for h,p in man),len(man))
b=L('B-relecture/REFERENCES-AU-REPERE-RELUES-280.csv')
t('B1 280 références distinctes',len(b)==280 and len({x['référence'] for x in b})==280)
t('B2 279 fidèles, 1 introuvable',sum(1 for x in b if x['chiffre fidèle à la source']=='oui')==279)
t('B3 18 lignes corrigées',sum(1 for x in b if x['le programme s’était trompé de ligne']=='oui')==18)
t('B4 chaque chiffre fidèle a sa citation et son empreinte',all(x['citation exacte'] and len(x['empreinte SHA-256 de la pièce'])==64 for x in b if x['chiffre fidèle à la source']=='oui'))
t('B5 pertinence et attribution non déclarées examinées',all(x['pertinence pour l’événement']=='non examinée' for x in b))
J=json.load(open(os.path.join(R,'chemins-119','CHEMINS-119-COMPLETS-v3.json'),encoding='utf-8'))
t('H1 119 chemins, chacun avec un événement',len(J)==119 and all(j['evenement_propose'] and j['evenement_propose']['evenement'] for j in J))
t('H2 aucun événement répété',len({j['evenement_propose']['evenement'] for j in J})==119)
t('H3 aucun seuil à fixer',not [j for j in J if j['evenement_propose']['seuil']=='à fixer'])
k=collections.Counter(j['statut'] for j in J); t('H4 statuts',k=={'défini':32,'à approfondir':42,'événement de mesurabilité':45},dict(k))
E=[j['estimation_proposee'] for j in J]
t('H5 119 estimations par pas de 5, entre 5 et 95',all(e['centrale_pct']%5==0 and 5<=e['centrale_pct']<=95 for e in E))
t('H6 fourchette encadrant la centrale, confiance renseignée, pour et contre écrits',all(e['fourchette_de_jugement_pct'][0]<=e['centrale_pct']<=e['fourchette_de_jugement_pct'][1] and e['confiance'] in ('faible','moyenne','élevée') and e['raisonnement']['pour'][0] and e['raisonnement']['contre'][0] for e in E))
t('H7 toutes marquées « non adoptée »',all('non adoptée' in e['nature'] for e in E))
t('H8 aucun événement déclaré mesure propre du chemin',all(str(j.get('relecture_editoriale',{}).get('mesure_propre_du_chemin','')).startswith('non') for j in J))
d={j['chemin']:j['estimation_proposee']['centrale_pct'] for j in J}
t('H9 emboîtements (30, 30, 35 au référentiel)',d['f-service-client-cas-2:retrait']<=30 and d['f-informatique-cas-3:retrait']<=30 and d['f-achats-cas-1:delegation']<=35)
print('RESULTAT :','tous les contrôles passent' if ok else 'au moins un contrôle échoue'); sys.exit(0 if ok else 1)
