# python3 -I rejouer.py — bibliothèque standard ; chemins normalisés en POSIX (fonctionne sous Windows).
import csv,json,hashlib,os,sys,collections
R=os.path.dirname(os.path.abspath(__file__)); ok=True
def L(p): return list(csv.DictReader(open(os.path.join(R,*p.split('/')),encoding='utf-8'),delimiter=';'))
def t(n,c,d=''):
    global ok; ok&=bool(c); print(('OK   ' if c else 'ECHEC')+' '+n+(' : '+str(d) if d!='' else ''))
man=[l.rstrip('\n').split('  ',1) for l in open(os.path.join(R,'MANIFESTE-SHA256.txt'),encoding='utf-8') if l.strip()]
t('M1 empreintes',all(hashlib.sha256(open(os.path.join(R,*p.split('/')),'rb').read()).hexdigest()==h for h,p in man),len(man))
pres={os.path.relpath(os.path.join(d,f),R).replace(os.sep,'/') for d,_,fs in os.walk(R) for f in fs if '__pycache__' not in d}-{'MANIFESTE-SHA256.txt','RESULTAT-DES-CONTROLES.txt'}
t('M2 aucun fichier hors manifeste',pres=={p for h,p in man})
b=L('B-relecture/REFERENCES-HORS-REPERE-RELUES.csv')
t('B1 56 références relues',len(b)==56 and len({x['référence'] for x in b})==56)
t('B2 19 lignes corrigées',sum(1 for x in b if x['le programme s’était trompé de ligne']=='oui')==19)
t('B3 chaque ligne a une citation et une empreinte',all(x['citation exacte (ligne)'] and len(x['empreinte SHA-256 de la pièce'])==64 for x in b))
t('B4 pertinence et attribution non déclarées examinées',all(x['pertinence pour l’événement']=='non examinée' and x['attribution à l’IA']=='non examinée' for x in b))
d=L('D-scenarios/SCENARIOS-133-ETAT-DOCUMENTAIRE.csv'); l=L('D-scenarios/LIENS-SCENARIOS-CHEMINS-PRATIQUES.csv'); c=L('D-scenarios/COUVERTURE-CHEMINS-ET-PRATIQUES.csv')
t('D1 133 scénarios, tous avec état documentaire',len(d)==133 and all(x['état documentaire'] for x in d))
t('D2 120 citations retrouvées mot pour mot',sum(1 for x in d if x['état de la citation dans le corpus local'].startswith('citation retrouvée mot'))==120)
t('D3 scénario sans lien = raison écrite',all(x['raison de non-rattachement'] for x in d if not x['chemins thématiques reliés'] and not x['pratiques reliées']),sum(1 for x in d if x['raison de non-rattachement']))
t('D4 353 liens, aucun déclaré causal',len(l)==353 and all(x['causalité étayée']=='non' for x in l))
t('D5 43 pratiques et 56 chemins avec état explicite',collections.Counter(x['type'] for x in c)=={'pratique':43,'chemin thématique':56})
j=L('C-probabilites/JUSTIFICATION-PROPRE-DES-104-VERDICTS.csv')
t('C1 104 justifications, ancrage et limites renseignés',len(j)==104 and all(x['ancrage'] and x['limites propres'] for x in j))
J=json.load(open(os.path.join(R,'chemins-119','CHEMINS-119-EVENEMENTS-PROPOSES-v2.json'),encoding='utf-8')); o=L('chemins-119/REPONSES-AUX-32-OBSERVATIONS.csv')
k=collections.Counter(x['statut'] for x in J); t('H1 119 chemins ; statuts après relecture',k=={'défini':29,'à approfondir':45,'sans indicateur honnête':45},dict(k))
t('H2 32 réponses, aucune mesure propre revendiquée',len(o)==32 and all(x['mesure propre du chemin']=='non' and x['réponse'] for x in o))
t('H3 aucune probabilité',not any(z in json.dumps(J) for z in ('centrale_pct','fourchette')))
print('RESULTAT :','tous les contrôles passent' if ok else 'au moins un contrôle échoue'); sys.exit(0 if ok else 1)
