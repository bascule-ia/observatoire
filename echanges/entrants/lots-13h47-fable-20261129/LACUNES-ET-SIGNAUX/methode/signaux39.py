# -*- coding: utf-8 -*-
import json,re,csv,collections,hashlib
B='/home/user/bascule_paquet/'; H=B+'continu-2026-11-29/'
F=json.load(open(B+'etape3-2026-11-29/recu/FICHES-EFFECTIVEMENT-INTEGREES.json',encoding='utf-8'))['fiches']
R=json.load(open(B+'etape3-2026-11-29/recu/REFERENCE-EVENEMENTS.json',encoding='utf-8'))['evenements']
RG={q['code']:q for q in json.load(open(B+'etape3-2026-11-29/recu/REFERENCES-DES-GRANDEURS.json',encoding='utf-8'))}
E1='publication existante, attestée par une pièce du corpus'; E2='source existante mais non périodique : actes, décisions ou communiqués, à surveiller au fil de l’eau'; E3='signal imprécis : ni producteur ni publication nommés'; E4='publication existante, édition suivante non garantie'
A='annuel';T='trimestriel';M='mensuel';I='irrégulier';N='non établi'
# événement -> liste, dans l'ordre des signaux du référentiel : (producteur, rythme, niveau, mot-clé d'organisme pour l'adresse, remarque)
S={
'EVT-AUT-C2':[('Fournisseurs de modèles et bases publiques d’incidents',I,E2,'Palisade|OpenAI','Aucune base n’est désignée ; deux recensements existent (REF-AUT-41, REF-AUT-42), publiés par des tiers.'),('Agence nationale de sécurité des systèmes d’information',A,E1,'ANSSI','Le panorama annuel ne ventile pas les incidents d’agents.')],
'EVT-AUT-A1':[('Organisme d’évaluation indépendant (METR)',I,E4,'METR','Dernière mesure du 7 avril 2026 ; la fiche note que la page n’est plus mise à jour depuis le 8 septembre 2026.'),('Instituts qui organisent des panels de prévision',I,E4,'','Deux panels cités au dossier, sans calendrier.')],
'EVT-AUT-A4':[('Sénat et Assemblée nationale, dossier législatif',I,E2,'Sénat','État au 17 novembre 2026 : texte modifié par l’Assemblée, non promulgué.')],
'EVT-EDU-C1':[('Direction de l’évaluation du ministère de l’éducation',A,E1,'Depp','Résultats par origine sociale publiés chaque été.')],
'EVT-EDU-A2':[('Direction de l’évaluation et conseil scientifique de l’éducation',I,E2,'DGESCO','Aucune évaluation annoncée avec date.')],
'EVT-EDU-B2':[('Ministère de l’éducation, bulletin officiel',I,E2,'Depp','Publication hebdomadaire, mais l’acte attendu n’a pas de calendrier.'),('Parlement',I,E2,'','Aucun rapport désigné.')],
'EVT-EDU-B1':[('Ministère de l’éducation, dossier annuel des examens',A,E1,'Ministère','Cas de fraude publiés pour la session 2025 (REF-EDU-FRAUDE-BAC-2025).')],
'EVT-FIN-B1':[('Sociétés cotées, résultats trimestriels',T,E1,'AMF','Signal indirect : il éclaire les valorisations, pas l’indice lui-même.'),('Banques centrales et autorités de marché, rapports de stabilité financière',A+' ou semestriel',E1,'Banque d.Angleterre','Trois rapports au corpus (2026).')],
'EVT-FIN-B3':[('Agences de notation',I,E2,'','Aucune pièce d’agence de notation au registre pour cet événement : le signal repose sur les rapports de stabilité.')],
'EVT-FIN-C2':[('Observatoire de la sécurité des moyens de paiement',A,E1,'OSMP','Rapport 2025 au corpus (septembre 2026).')],
'EVT-IND-A2':[('Fédération internationale de la robotique',A,E1,'Fédération|IFR','Source intéressée ; chiffre de 2025 publié à l’automne 2026.'),('Institut national de la statistique, enquête de conjoncture',T,E4,'','Aucune pièce de cette enquête au registre pour cet événement.')],
'EVT-IND-B4':[('Entreprises utilisatrices et fabricants',I,E2,'Fédération','Communication d’entreprise : source intéressée.'),('Instances représentatives du personnel',I,E3,'','Comptes rendus rarement publics.')],
'EVT-IND-A3':[('Direction de la sécurité sociale et assurance maladie',A,E1,'sécurité soc|DSS','Rapport annuel annexé au projet de loi de financement.')],
'EVT-LIE-B2':[('Organisme d’études sur les conditions de vie',N,E4,'Crédoc','Une seule édition connue (janvier 2026) ; « annuelles » n’est pas établi.')],
'EVT-LIE-A1':[('Registres publics d’essais cliniques',I,E2,'','Aucun registre désigné ni interrogé dans le dossier.'),('Autorité de santé',I,E2,'','Aucun avis en cours identifié.')],
'EVT-LIE-B1':[('Parlement, dossiers législatifs',I,E2,'Sénat','La loi d’août 2026 sur les mineurs et les réseaux sociaux est un antécédent à distinguer.')],
'EVT-ORG-A2':[('Office statistique européen, enquête sur le numérique dans les entreprises',A,E1,'Eurostat','Publication en début d’année.')],
'EVT-ORG-B3':[('Fédération du commerce en ligne',A,E1,'Fevad','Bilan annuel et étude avec un institut.'),('Autorité de la concurrence',I,E2,'concurrence','Suites d’un avis : sans calendrier.')],
'EVT-ORG-C1':[('Fournisseurs de services en nuage',I,E2,'Amazon|Cloudflare','Rapports publiés après chaque panne, par l’entreprise concernée.')],
'EVT-POP-A2':[('Conseils départementaux',I,E2,'Département','Délibérations dispersées, sans recensement.'),('Caisse nationale de solidarité pour l’autonomie',I,E2,'','Aucune publication désignée.')],
'EVT-POP-B2':[('Office statistique européen, enquête auprès des ménages',A,E1,'Eurostat','Ventilation par degré d’urbanisation disponible (REF-POP-IAG-RURAL-2025).')],
'EVT-POP-A3':[('Institut national de la statistique',I,E1,'Insee','Mesure de l’illectronisme publiée pour 2021 et 2025 : rythme non annuel.')],
'EVT-POP-A1':[('Office statistique européen',A,E1,'Eurostat','« Chaque hiver » selon le référentiel.')],
'EVT-POP-C2':[('Opérateur public de l’emploi, enquête sur les besoins en main-d’œuvre',A,E1,'France Travail','Publication au printemps.')],
'EVT-POU-B1':[('Organisme de mesure de la diffusion de la presse',M,E1,'Media Leader','Classement connu par la presse spécialisée ; la source d’origine n’est pas au corpus.'),('Organisations de la presse et Parlement',A,E4,'Sénat','« Rapports annuels du secteur » : aucun n’est désigné.')],
'EVT-POU-B3':[('Service de vigilance contre les ingérences numériques',I,E1,'VIGINUM','Rapports publiés après chaque scrutin.'),('Conseil constitutionnel',I,E2,'','Décision de proclamation attendue au printemps 2027.')],
'EVT-POU-A3':[('Gouvernement et Parlement, projets de loi de sécurité',I,E2,'Conseil constitutionnel','La loi n° 2026-798 du 18 août 2026 porte déjà le terme à fin 2030 et étend les lieux concernés.'),('Comité d’évaluation de l’expérimentation',I,E4,'CNIL','Un rapport est dû au Parlement avant le 30 septembre 2030 selon la fiche.')],
'EVT-RES-T2':[('Gestionnaire du réseau de transport d’électricité, bilan électrique',A,E1,'RTE','Publication en février.'),('Commission de régulation de l’énergie',I,E2,'','Délibérations sans calendrier.')],
'EVT-RES-C1':[('Commission de régulation de l’énergie',I,E2,'RTE','L’adresse disponible est celle du gestionnaire de réseau, non du régulateur.')],
'EVT-RES-A3':[('Régulateur des communications, enquête « Pour un numérique soutenable »',A,E1,'Arcep','Édition 2026 au corpus.')],
'EVT-RES-A1':[('Tribunaux administratifs',I,E2,'','Aucune base de suivi désignée.'),('Autorité environnementale',I,E2,'','Avis publiés au cas par cas.')],
'EVT-SAN-A1':[('Ministère de la santé et institut du cancer',I,E2,'Ministère','Aucun calendrier annoncé.')],
'EVT-SAN-B2':[('Parlement, lois de financement de la sécurité sociale',A,E1,'DREES','Le texte annuel existe ; rien n’indique qu’il traitera ce sujet.'),('Assurance maladie et syndicats médicaux, avenants conventionnels',I,E2,'','Sans calendrier.')],
'EVT-SAN-C1':[('Éditeurs d’assistants',I,E2,'CNIL','Source intéressée ; l’adresse disponible est celle de l’autorité des données.')],
'EVT-SAN-C2':[('Autorité de santé, bilan des événements indésirables graves',A,E1,'Haute Autorité','Bilan 2025 au corpus (REF-SAN-EIGS-2025) ; il ne ventile pas par outil.')],
'EVT-SCI-C1':[('Équipes de recherche en bibliométrie',I,E4,'Tübingen|Stanford','Deux études connues, aucune suite annoncée.')],
'EVT-SCI-B2':[('Opérateur public du calcul, rapport d’activité',A,E4,'GENCI','Le rapport existe ; le facteur de saturation n’y est pas un indicateur suivi.')],
'EVT-SCI-A2':[('Opérateur public du calcul',A,E1,'GENCI','Mise à disposition annoncée pour 2027.')],
'EVT-SCI-A1':[('Agences du médicament',I,E2,'','Décisions publiées au cas par cas.'),('Registres publics d’essais cliniques',I,E2,'ACT EU|Insilico','')],
'EVT-SCI-B1':[('Registre public d’essais cliniques',I,E2,'Insilico','Le promoteur est la source de l’annonce : intéressée.')],
'EVT-STA-B1':[('Établissements de santé',I,E2,'ANSSI','Communiqués au cas par cas ; l’adresse disponible est celle de l’agence de sécurité.')],
'EVT-STA-C1':[('Autorités publiques, retours d’expérience',I,E2,'ANSSI|ENTSO','Deux précédents au corpus (2021, 2026).')],
'EVT-STA-B3':[('Autorité des données, rapport annuel',A,E1,'CNIL','Publication au printemps.')],
'EVT-VAL-T1':[('Office statistique européen, indice de prix de production des services',T,E1,'Eurostat','Série trimestrielle (REF-VAL-PRIX-J62-2026T2).')],
'EVT-VAL-A1':[('Institut national de la statistique, publication annuelle sur les salaires',A,E1,'Insee','Édition d’octobre 2026 au corpus.')],
'EVT-VAL-C4':[('Direction de la sécurité sociale, rapport d’évaluation annexé',A,E1,'sécurité soc','Annexe au projet de loi de financement.')],
}
rows=[]
for f in F:
    for ev in f['evenements']:
        r=R[ev]['raisonnement']; sig=r.get('signaux_de_revision') or []; assert len(sig)==len(S[ev]),(ev,len(sig),len(S[ev]))
        cs=sorted({c for c in re.findall(r'REF-[A-Z0-9][A-Za-z0-9_.\-]+',json.dumps(R[ev],ensure_ascii=False)) if c in RG})
        for s,(prod,ry,niv,kw,rem) in zip(sig,S[ev]):
            adr='';ref='';dp=''
            if kw:
                for c in cs:
                    if re.search(kw,RG[c]['organisme'],re.I) and (RG[c].get('url') or '').startswith('http'): adr=RG[c]['url']; ref=c; dp=RG[c].get('date_publication') or ''; break
            rows.append({'fiche':f['id'],'événement':ev,'titre de l’événement':R[ev]['titre'],'signal au référentiel':s,'indicateur ou acte à surveiller':R[ev]['definition'].get('critere_de_constat') or '','producteur':prod,'rythme':ry,
              'existence de la publication':niv,'référence du registre qui l’atteste':ref,'dernière publication au corpus':dp,'adresse':adr or 'aucune adresse au registre pour ce producteur',
              'ce qui ferait monter (référentiel)':' | '.join(r.get('ferait_monter') or []),'ce qui ferait baisser (référentiel)':' | '.join(r.get('ferait_baisser') or []),'remarque':rem,
              'profondeur':'qualifié d’après le registre des références et les fiches ; adresse non rouverte le 29 novembre 2026'})
with open(H+'paquet9/signaux/SIGNAUX-DES-39-FICHES.csv','w',encoding='utf-8',newline='') as f_:
    w=csv.DictWriter(f_,fieldnames=list(rows[0].keys()),delimiter=';'); w.writeheader(); w.writerows(rows)
print(len(rows),len({r['fiche'] for r in rows}),collections.Counter(r['existence de la publication'][:40] for r in rows)); print(collections.Counter(r['rythme'] for r in rows)); print(sum(1 for r in rows if r['adresse'].startswith('http')), sum(1 for r in rows if not r['ce qui ferait monter (référentiel)']))
