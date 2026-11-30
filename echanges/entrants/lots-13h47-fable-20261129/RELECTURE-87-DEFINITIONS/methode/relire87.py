# -*- coding: utf-8 -*-
import json,csv,collections,copy
H='/home/user/bascule_paquet/continu-2026-11-29/'
J=json.load(open(H+'paquet4/chemins-119/CHEMINS-119-COMPLETS-v3.json',encoding='utf-8'))
rel={l.split(' | ')[0].strip() for l in open('/root/.claude/uploads/c88c0367-6e61-596e-a95f-6a384ed39ca4/f01a9819-REPRISE-FABLE-AVEC-RELECTURE.txt',encoding='utf-8') if l.startswith('f-')}
OK='tenable en l’état'; TI='à corriger : titre ou périmètre'; EC='à corriger : échéance non datée'; CR='à corriger : critère de constat insuffisant'; AN='fenêtre à préciser : antécédent trouvé ou possible'; TR='presque certain : peu informatif'; ME='tenable comme événement de mesurabilité ; n’informe pas sur le niveau de la pratique'; ST='à corriger : statut ou nature du lien'
FEN='Seul un fait postérieur au 29 novembre 2026 compte.'
# chemin -> (verdict, observation, corrections {champ: valeur})
X={
'f-direction-cas-1:delegation':(CR,'L’événement dépend d’une question que le rapport ne pose pas aujourd’hui : s’il ne la pose pas, rien n’est constatable. Le seuil de 5 sociétés n’a aucun point de départ.',{}),
'f-direction-cas-3:maintien':(OK,'Même série que EVP-PD3-C1 ; les deux événements s’excluent presque. Échéance « enquête publiée en 2029 » datée par l’année.',{}),
'f-direction-cas-3:assistance':(CR,'Soixante répondants : un écart de huit points est dans la marge d’un si petit échantillon. Source qui vend de la formation.',{}),
'f-direction-cas-4:sans_ia':(TI,'Le titre dit « classique », mais l’indicateur européen compte toute analyse de données, y compris celle qui utilise l’IA.',{'titre':'L’analyse de données se diffuse dans les entreprises'}),
'f-direction-cas-5:assistance':(CR,'Territoire : plusieurs pays, France non isolée ; une seule vague connue. L’événement ne mesure pas la France.',{}),
'f-direction-cas-5:retrait':(AN,'« Un cas documenté » : aucune vérification d’un cas antérieur n’a été faite.',{'conditions':FEN}),
'f-finance-et-comptabilite-cas-2:retrait':(CR,'Le rapport ne ventile pas ses constats par outil ; une « mention » est un seuil très bas et dépend de la rédaction du rapport.',{}),
'f-finance-et-comptabilite-cas-3:delegation':(AN,'« Une offre commercialisée » : existence d’une offre antérieure non vérifiée ; « sans validation unitaire » demandera une lecture des conditions générales.',{'conditions':FEN}),
'f-rh-et-recrutement-cas-2:maintien':(OK,'Question identifiée (analyser les CV ou examiner des candidatures) ; dépend de la reconduction d’un module complémentaire.',{}),
'f-rh-et-recrutement-cas-2:sans_ia':(ST,'C’est un événement de mesurabilité (publication d’un chiffre) classé « à approfondir ».',{'statut':'événement de mesurabilité'}),
'f-rh-et-recrutement-cas-1:maintien':(CR,'Le constat repose sur un comptage de Bascule, et le dénominateur dépend de la règle de repérage : 23 accords avec une règle, 21 avec une autre (constaté ce jour sur REF-PRR-040). La règle doit être écrite dans la définition.',{'critere_de_constat':'Comptage sur la base publique des accords, avec la règle du lot 13 : thème ou titre contenant « GPEC », « GEPP », « gestion prévisionnelle » ou « parcours professionnels » ; accord compté s’il contient au moins une mention de l’IA.'}),
'f-rh-et-recrutement-cas-1:delegation':(AN,'Existence d’une décision antérieure non vérifiée.',{'conditions':FEN}),
'f-rh-et-recrutement-cas-4:maintien':(CR,'Enquête de deux éditeurs, échantillon non décrit, une seule édition.',{}),
'f-rh-et-recrutement-cas-4:assistance':(CR,'Même enquête, mêmes limites ; « régulièrement » n’est pas défini.',{}),
'f-commercial-et-vente-cas-1:assistance':(TI,'Le titre parle du commerce ; la population retenue est celle des services hors secteur financier.',{'titre':'Les services utilisent davantage l’IA pour le marketing et les ventes'}),
'f-commercial-et-vente-cas-3:assistance':(CR,'Part relative : elle peut baisser alors que l’usage monte. Lien avec la négociation très lointain.',{}),
'f-commercial-et-vente-cas-3:retrait':(AN,'Existence d’une décision française antérieure non vérifiée.',{'conditions':FEN}),
'f-marketing-et-communication-cas-3:retrait':(AN,'Une recherche en ligne du 29 novembre 2026 n’a trouvé aucun avis du jury portant sur une publicité générée par IA ; ce n’est pas une preuve d’absence, la base des avis n’ayant pas été interrogée.',{'conditions':FEN}),
'f-marketing-et-communication-cas-4:maintien':(CR,'Enquête de volontaires d’un média professionnel ; reconduction non garantie.',{}),
'f-achats-cas-1:maintien':(CR,'Chiffre de seconde main, échantillon non décrit ; mesure la dépendance, non la pratique.',{}),
'f-achats-cas-1:sans_ia':(CR,'Dernier chiffre : fin 2023, rond, de seconde main. La date de constat (31 décembre 2028) suppose une publication qui n’est pas régulière.',{'echeance':'chiffre publié avant le 31 décembre 2028'}),
'f-production-et-operations-cas-2:delegation':(EC,'« Prochaine édition » n’est pas une date ; l’enquête paraît tous les cinq ans environ. Territoire : Union européenne.',{'echeance':'édition publiée avant le 31 décembre 2030'}),
'f-production-et-operations-cas-4:maintien':(EC,'« Prochaine édition » n’est pas une date.',{'echeance':'édition publiée avant le 31 décembre 2030'}),
'f-production-et-operations-cas-4:delegation':(EC,'Même remarque ; territoire : Union européenne.',{'echeance':'édition publiée avant le 31 décembre 2030'}),
'f-service-client-cas-1:maintien':(CR,'La base du pourcentage (tous les clients, ou ceux qui ont eu une difficulté) n’est pas établie.',{}),
'f-service-client-cas-1:retrait':(AN,'Des décisions existent déjà pour les démarches administratives.',{'conditions':FEN+' Une décision visant une entreprise privée ou une administration compte ; un texte général ne compte pas.'}),
'f-service-client-cas-2:sans_ia':(CR,'Dernière étude : 2021 ; rien n’indique qu’une nouvelle édition paraîtra avant la limite de 2028. Source professionnelle.',{}),
'f-service-client-cas-3:maintien':(OK,'Quasi-complément de EVP-PSC1-A1, à une autre édition : à garder ou à écarter selon l’arbitrage déjà posé.',{}),
'f-service-client-cas-3:retrait':(AN,'Existence d’un cas antérieur non vérifiée.',{'conditions':FEN}),
'f-informatique-cas-2:maintien':(CR,'Territoire : monde, France non isolée ; répondants volontaires.',{}),
'f-informatique-cas-2:retrait':(AN,'Antécédent trouvé : l’agence a publié le 4 octobre 2024, avec son homologue allemande, des recommandations sur les assistants de programmation. Un document qui recommande n’est pas un document qui restreint.',{'evenement':'L’agence nationale de sécurité des systèmes d’information publie, après le 29 novembre 2026, une règle ou une recommandation qui interdit ou restreint l’usage d’assistants ou d’agents de code pour une catégorie de systèmes.','conditions':'Les recommandations du 4 octobre 2024 ne comptent pas. Un guide de bonnes pratiques sans restriction ne compte pas.'}),
'f-informatique-cas-1:sans_ia':(CR,'« Offres souveraines » n’est pas défini par l’enquête de façon stable ; source intéressée.',{}),
'f-informatique-cas-1:assistance':(CR,'Cinquante-quatre répondants européens : seuil non interprétable ; France non isolée.',{}),
'f-informatique-cas-1:delegation':(CR,'Mesure une opinion sur l’avenir, non un remplacement de logiciels.',{}),
'f-informatique-cas-3:assistance':(TI,'Le titre parle des entreprises du numérique ; la population retenue est l’ensemble des entreprises.',{'titre':'Les entreprises utilisent davantage l’IA pour la sécurité informatique'}),
'f-juridique-cas-3:maintien':(OK,'Question identifiée, baromètre annuel.',{}),
'f-juridique-cas-3:delegation':(CR,'La formule « part maximale » reprend un intitulé du registre que je n’ai pas relu dans la pièce : la question exacte du baromètre doit être citée avant toute estimation.',{}),
'f-juridique-cas-2:maintien':(OK,'Question identifiée, baromètre annuel.',{}),
'f-juridique-cas-2:delegation':(AN,'Des contentieux anciens existent sur les services juridiques en ligne.',{'conditions':FEN+' La décision doit viser un service fondé sur l’IA générative.'}),
'f-administration-et-secretariat-cas-1:retrait':(AN,'Existence d’un cas antérieur non vérifiée.',{'conditions':FEN}),
'f-administration-et-secretariat-cas-2:retrait':(AN,'Un contentieux est en cours ; des retraits antérieurs d’algorithmes publics ne sont pas exclus.',{'conditions':FEN}),
'f-administration-et-secretariat-cas-3:assistance':(CR,'Répondants déjà exposés à l’IA : non représentatif des agents publics.',{}),
# événements de mesurabilité à part
'f-administration-et-secretariat-cas-3:maintien':(TR,'Les effectifs par profession sont publiés chaque année : l’événement est presque certain et n’apprend rien. Mieux vaut laisser ce chemin sans événement propre, ou le rattacher à EVP-PAS3-C1.',{}),
'f-administration-et-secretariat-cas-1:sans_ia':(TR,'Un observatoire public publie déjà ce type de part : événement très probable, peu informatif.',{}),
'f-service-client-cas-2:retrait':(ST,'Ce n’est pas une mesure mais un cas : la nature du lien doit être « cas direct ». Cas particulier de EVP-PD3-B1.',{'lien':'cas direct'}),
'f-informatique-cas-3:retrait':(ST,'Ce n’est pas une mesure mais un cas, suite de EVP-PI3-B1.',{'lien':'cas direct'}),
'f-rh-et-recrutement-cas-3:retrait':(ST,'Ce n’est pas une mesure mais un cas documenté.',{'lien':'cas direct'}),
'f-achats-cas-1:delegation':(ST,'Publication par une seule entreprise : c’est un cas, proche de EVP-PCV3-A1.',{'lien':'cas direct'}),
'f-service-client-cas-2:delegation':(CR,'Un chiffre de communication d’entreprise suffirait à réaliser l’événement, alors que le critère exige une méthode décrite : les deux se contredisent.',{}),
'f-achats-cas-3:delegation':(CR,'Même remarque : la source attendue est un éditeur, source intéressée.',{}),
}
DIRECT='cas direct : un seul cas, qui serait une occurrence du chemin sans en mesurer la fréquence'
rows=[]; N=0
for j in J:
    k=j['chemin']
    if k in rel: continue
    N+=1; e=j['evenement_propose']; avant={'titre':j['titre'],'statut':j['statut'],'evenement':e['evenement'],'echeance':e['echeance'],'conditions':e['conditions'],'critere_de_constat':e['critere_de_constat'],'lien':j['relecture_editoriale']['nature_du_lien']}
    v,obs,cor=X.get(k,(ME,'Événement du type « une mesure est publiée » : sept champs présents, critère exigeant une méthode décrite. Il constate que le chemin devient mesurable.',{}))
    ch=[]
    for c,val in cor.items():
        if c=='titre': j['titre']=val; e['titre']=val
        elif c=='statut': j['statut']=val
        elif c=='lien': j['relecture_editoriale']['nature_du_lien']=DIRECT
        elif c=='conditions': e['conditions']=e['conditions'].rstrip()+' '+val
        else: e[c]=val
        ch.append(c)
    j['relecture_du_29_novembre']={'verdict':v,'observation':obs,'champs_corriges':ch,'lecteur':'Fable, auteur de la définition : relecture non indépendante'}
    rows.append({'chemin':k,'fonction':j['fonction'],'pratique':j['pratique'],'statut':j['statut'],'titre':j['titre'],'événement':e['evenement'],'seuil':e['seuil'],'échéance':e['echeance'],'verdict':v,'observation':obs,
      'champs corrigés':' ; '.join(ch),'titre avant':avant['titre'] if 'titre' in ch else '','échéance avant':avant['echeance'] if 'echeance' in ch else '','événement avant':avant['evenement'] if 'evenement' in ch else '',
      'lecteur':'Fable, auteur de la définition : relecture non indépendante'})
assert N==87 and not (set(X)-{r['chemin'] for r in rows}),set(X)-{r['chemin'] for r in rows}
for j in J:
    if j['chemin']=='f-service-client-cas-3:sans_ia':
        j['evenement_propose']['echeance_avant_correction']=j['evenement_propose']['echeance']; j['evenement_propose']['echeance']='édition de l’enquête du Défenseur des droits publiée avant le 31 décembre 2030'
json.dump(J,open(H+'paquet11/chemins-119/CHEMINS-119-COMPLETS-v4.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
with open(H+'paquet11/chemins-119/RELECTURE-DES-87-DEFINITIONS.csv','w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys()),delimiter=';'); w.writeheader(); w.writerows(rows)
print(len(rows),collections.Counter(r['verdict'] for r in rows)); print(sum(1 for r in rows if r['champs corrigés']),collections.Counter(j['statut'] for j in J))
print(len({j['evenement_propose']['evenement'] for j in J}))
