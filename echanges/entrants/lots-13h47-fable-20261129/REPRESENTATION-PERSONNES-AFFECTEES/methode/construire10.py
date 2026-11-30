# -*- coding: utf-8 -*-
import json,re,csv,collections,hashlib,sys,os
B='/home/user/bascule_paquet/'; H=B+'continu-2026-11-29/'; sys.path.insert(0,H); import familles as fm
REG=json.load(open(B+'etape3-2026-11-29/recu/REGISTRE-ACTEURS-DETAILLE.json',encoding='utf-8'))
ROLE={}
for r in REG: ROLE.setdefault(r['code'],r['role'])
fm.FAM.insert(-1,('AUTRE','Autres personnes désignées (filmées, isolées, soumises à un système, familles)',r'personnes (filmées|isolées|soumises|exposées|visées|aidées|ne maîtrisant|peu à l|sans domicile)|^familles|internaute|passants|jeunes (en|qui)|résidents surveillés|manifestants'))
def src(k,frag,w=40,n=420):
    p=H+'paquet10/sources/%s.txt'%k; t=open(p,encoding='utf-8').read(); i=t.find(frag); assert i>=0,(k,frag); return t[max(0,i-w):i+n], hashlib.sha256(open(H+'paquet10/sources/%s.html'%k,'rb').read()).hexdigest()
URL=json.load(open(H+'fetch10.json',encoding='utf-8'))
URL['AGE']['url']='https://www.monparcourshandicap.gouv.fr/glossaire/cdca-0'; URL['PLAT']['url']='https://www.arpe.gouv.fr/'
OUI='une représentation instituée existe'; PART='une représentation existe pour une partie du groupe seulement'; NON='aucune représentation instituée trouvée'; NR='non recherché en ligne : seuls les acteurs du registre sont cités'
# famille -> (statut, instance ou organisation, clé de source lue, fragment, acteurs du registre, limite)
T={
'PAT':(OUI,'Associations agréées d’usagers du système de santé, qui siègent dans les instances hospitalières et de santé publique','PAT','Cet agrément est obligatoire',['ACT-SAN-FAS','ACT-POP-ASSOC'],'Représentation dans les instances de santé ; rien n’établit qu’elle soit consultée sur le déploiement d’un outil d’IA donné.'),
'CONS':(OUI,'Associations nationales de consommateurs agréées (14 selon la page officielle), qui peuvent agir en justice pour l’intérêt collectif','CONS','Il existe 14 associations nationales',['ACT-FIN-CONSO','ACT-PCV-ASSOC-CONSO','ACT-PSC-04'],'Défense collective et action en justice ; aucun siège dans les décisions des entreprises. Les utilisateurs d’un agent d’IA ne forment pas un groupe représenté en tant que tel.'),
'ELE':(OUI,'Associations de parents d’élèves, représentées au conseil d’école, au conseil d’administration des collèges et lycées et au conseil supérieur de l’éducation','ELE','Dans quelles instances',['ACT-EDU-SYND-AUTRES','ACT-EDU-SYND-SNES'],'La page lue porte sur les parents ; la représentation des élèves eux-mêmes et des étudiants n’a pas été recherchée.'),
'SAL':(PART,'Comité social et économique, consulté sur l’introduction de nouvelles technologies dans les entreprises d’au moins 50 salariés ; organisations syndicales représentatives','SAL','Le CSE est informé et consulté',['ACT-CFDT','ACT-CGT','ACT-FO','ACT-CFECGC','ACT-CFTC','ACT-UNSA','ACT-SOLIDAIRES','ACT-PRR-CSE','ACT-PD-CSE','ACT-IND-FED-SYND-METAUX'],'Les consultations citées valent pour les entreprises d’au moins 50 salariés : les salariés des plus petites n’ont pas cette instance. La page lue est celle de l’organisme de prévention, non le code du travail.'),
'AGE':(OUI,'Conseil départemental de la citoyenneté et de l’autonomie, où siègent des représentants des personnes âgées, des personnes handicapées et de leurs aidants','AGE','Le Conseil départemental de la citoyenneté',['ACT-POP-ASSOC','ACT-LIE-ASSOS','ACT-POP-CNSA-CONSEIL','ACT-POP-HCFEA'],'Instance consultative et départementale ; aucun pouvoir de décision sur les outils déployés par les établissements ou les éditeurs.'),
'PLAT':(PART,'Organisations représentatives des travailleurs indépendants des plateformes, reconnues par l’autorité des relations sociales des plateformes d’emploi','PLAT','Les organisations représentatives des travailleurs',['ACT-PL-ORG-LIVREURS','ACT-PL-ARPE','ACT-U2P','ACT-SNJ-JOURNALISTES'],'Vaut pour les livreurs et les chauffeurs ; d’après une recherche en ligne, moins de 3 100 votants sur environ 100 000 inscrits au premier scrutin. Les autres indépendants (graphistes, pigistes, micro-entrepreneurs) relèvent d’organisations professionnelles sans élection propre.'),
'PUB':(OUI,'Comités sociaux d’administration et organisations syndicales de la fonction publique',None,None,['ACT-PAS-CSA','ACT-PAS-FO-FP','ACT-PAS-SYND-FP-FAVORABLES','ACT-PAS-SYND-FP-OPPOSANTS'],'Établi par le registre seulement : la page officielle essayée n’a pas répondu. Le registre décrit lui-même une négociation d’accord sur l’IA avec ces syndicats.'),
'SOIG':(OUI,'Ordres professionnels et syndicats de professionnels de santé',None,None,['ACT-SAN-SYND-MED','ACT-SAN-CNOM','ACT-LIE-PROFS-SANTE'],'Établi par le registre seulement. Les secrétaires médicales et les internes ne sont pas couverts par ces acteurs.'),
'DOM':(PART,'Fédérations de l’aide à domicile et partenaires sociaux de la branche',None,None,['ACT-LIE-AIDE-DOMICILE-FED','ACT-POP-FEDERATIONS'],'Les acteurs du registre sont surtout des fédérations d’employeurs ; la représentation propre des salariées n’est pas établie par le registre.'),
'PREC':(PART,'Syndicats des centres d’appels ; comités sociaux et économiques des entreprises utilisatrices et de travail temporaire',None,None,['ACT-PSC-03','ACT-PRR-CSE','ACT-CGT','ACT-CFDT'],'Aucun acteur du registre ne représente spécifiquement les intérimaires ni les salariés des sous-traitants ; non recherché en ligne.'),
'AUT':(OUI,'Organisations d’auteurs et de traducteurs, syndicats de journalistes, collectifs de comédiens',None,None,['ACT-PMC-AUTEURS','ACT-SNJ-JOURNALISTES','ACT-PMC-DOUBLAGE'],'Établi par le registre seulement ; organisations professionnelles, sans siège dans les décisions des commanditaires.'),
'MIN':(PART,'Défenseur des enfants (recours, non représentation) ; associations familiales et de protection de l’enfance',None,None,['ACT-LIE-DDE','ACT-LIE-ASSOS','ACT-LIE-HCE'],'Un recours n’est pas une représentation. Le site du Défenseur des droits a interrompu la connexion le 29 novembre 2026.'),
'NUM':(PART,'Défenseur des droits (recours) ; associations d’aide et de défense des libertés',None,None,['ACT-DDD','ACT-SECOURS-CATH','ACT-SOCIETE-CIVILE','ACT-PAS-ODAP'],'Recours et plaidoyer associatif ; aucune instance où ces personnes siègent n’a été trouvée dans le registre.'),
'RIV':(PART,'Associations requérantes ; commission du débat public ; communes d’implantation',None,None,['ACT-RES-ASSOCIATIONS','ACT-RES-CNDP','ACT-RES-COLLECTIVITES'],'Le registre note lui-même que certains sites n’ont pas eu de concertation. Le régime des associations agréées de protection de l’environnement n’a pas pu être lu (page introuvable).'),
'PME':(OUI,'Organisations patronales des petites entreprises ; médiateur des entreprises ; organisations d’éditeurs de presse',None,None,['ACT-CPME','ACT-U2P','ACT-MEDIATEUR-ENT','ACT-APIG-DVP'],'Le registre précise que de petites rédactions sont hors des organisations d’éditeurs : la représentation ne couvre pas tout le groupe.'),
'SCI':(PART,'Académies ; instances des organismes de recherche',None,None,['ACT-SCI-ACADEMIES','ACT-SCI-HCERES-OFIS'],'Aucun acteur du registre ne représente les doctorants ni les relecteurs ; non recherché en ligne.'),
'DEB':(NON,'Aucune instance propre aux débutants, candidats ou demandeurs d’emploi parmi les acteurs du registre',None,None,[],'Non recherché en ligne : des organisations de chômeurs et d’étudiants existent peut-être ; leur rôle n’est pas établi ici.'),
'LECT':(PART,'Parlement pour les électeurs et les contribuables ; associations de défense des libertés',None,None,['ACT-SOCIETE-CIVILE','ACT-CNIL','ACT-DDD'],'Catégorie très large ; pour les lecteurs et le public de l’information, aucune représentation propre n’apparaît au registre.'),
'ACT':(NR,'Associations d’actionnaires : non établi',None,None,[],'La page de l’autorité des marchés essayée est introuvable ; aucun acteur du registre.'),
'ETR':(NON,'Aucune : ces personnes ne relèvent pas des institutions françaises',None,None,[],'Constat de structure, non de recherche : leur représentation relève de leurs propres États.'),
'FUT':(NON,'Aucune instance dotée d’un pouvoir n’a été trouvée',None,None,[],'Non recherché en ligne au-delà du registre.'),
'AUTRE':(NR,'Groupes désignés par leur situation, sans organisation identifiable',None,None,['ACT-CNIL','ACT-DDD'],'Personnes filmées, isolées ou soumises à un système : seul un recours individuel est identifié.'),
'SOI':('sans objet : la mention renvoie à l’acteur lui-même','—',None,None,[],'Mention « eux-mêmes » ou « ensemble ».'),
}
lib={c:l for c,l,_ in fm.FAM}
ecr=lambda p,rows: csv.DictWriter(open(p,'w',encoding='utf-8',newline=''),fieldnames=list(rows[0].keys()),delimiter=';')
FAMR=[];cnt=collections.Counter()
L=[]
for i,r in enumerate(REG,1):
    x=(r.get('personnes_affectees_non_representees') or '').strip()
    if not x or re.match(r'^(non applicable|—|sans objet)',x,re.I): continue
    fs=[]
    for p in fm.decoupe(x):
        for f in fm.familles(p):
            if f not in fs: fs.append(f)
    for f in fs: cnt[f]+=1
    st={T[f][0] for f in fs}
    synth=('famille non reconnue : non traité' if not fs else 'la mention « non représentées » est à reformuler : une représentation instituée existe pour tous les groupes cités' if st<={OUI} else
           'la mention est à nuancer : une représentation existe pour une partie des groupes cités' if (OUI in st or PART in st) else 'la mention n’est pas contredite par cette recherche')
    L.append({'ligne du registre':i,'acteur':r['code'],'thématique ou fonction':r.get('thematique',''),'personnes affectées citées (registre)':x,'familles reconnues':' ; '.join(lib[f] for f in fs),
      'état par famille':' | '.join('%s : %s'%(lib[f].split(',')[0],T[f][0]) for f in fs),'conclusion pour la ligne':synth,'formulation proposée':('représentation instituée existante ; sa participation à la décision en cause n’est pas établie' if st and st<={OUI} else 'représentation partielle ou indirecte ; participation à la décision non établie' if (OUI in st or PART in st) else 'aucune représentation instituée trouvée' if fs else 'non traité')})
for c,l,_ in fm.FAM:
    st,inst,k,frag,acts,lim=T[c]; pas='';sha='';url=''
    if k: pas,sha=src(k,frag); url=URL[k]['url']
    assert all(a in ROLE for a in acts),[a for a in acts if a not in ROLE]
    FAMR.append({'famille':l,'lignes du registre concernées':cnt[c],'état':st,'instance ou organisation':inst,'source officielle lue le 29 novembre 2026':url,'empreinte SHA-256 de la page':sha,'passage':pas,
      'acteurs du registre qui portent cette représentation':' ; '.join('%s (%s)'%(a,ROLE[a][:70]) for a in acts) or 'aucun','limite':lim})
for p,rows in ((H+'paquet10/REPRESENTATION-PAR-FAMILLE.csv',FAMR),(H+'paquet10/REPRESENTATION-PAR-LIGNE-DU-REGISTRE.csv',L)):
    w=ecr(p,rows); w.writeheader(); w.writerows(rows)
print(len(FAMR),len(L),collections.Counter(x['conclusion pour la ligne'][:48] for x in L)); print(collections.Counter(x['état'][:40] for x in FAMR)); print(sum(1 for x in FAMR if x['source officielle lue le 29 novembre 2026']))
