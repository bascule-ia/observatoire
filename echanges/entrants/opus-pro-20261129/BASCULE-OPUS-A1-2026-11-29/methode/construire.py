# -*- coding: utf-8 -*-
import json,csv,re,collections,hashlib,shutil
B='/home/user/bascule_paquet/'; H=B+'opus-2026-11-29/'; P=H+'A1/paquet/'
R=json.load(open(H+'recu/rendu/RENDU-AFFICHE.json',encoding='utf-8'))['fiches']
EV=json.load(open(H+'A1/_ecarts_evenements.json',encoding='utf-8'))['ecarts']
FI=json.load(open(H+'A1/_ecarts_fiches.json',encoding='utf-8'))['ecarts']
AC=json.load(open(H+'A1/_acteurs_affiches.json',encoding='utf-8'))
TROMP='erreur trompeuse'; OBST='obstacle de lecture'; PREF='préférence'
def full(ev):
    x=R[ev]; d=x['detail']; return ' '.join([x['carte'],d['probabilite'],d['qui_combien_quand'],d['acteurs'],d['autres_blocs']]+d['contexte_corrections_fiches']+[r['texte_complet'] for r in d['details_replies']])
def extrait(ev,pat,w=0):
    t=full(ev); m=re.search(pat,t); return t[max(0,m.start()-w):m.end()+w].replace('\n',' ') if m else ''
rows=[]
def add(typ,ev,fiche,objet,cat,aff,tab,constat,prop,ref,occ=1):
    rows.append({'type':typ,'événement':ev,'fiche':fiche,'objet':objet,'catégorie':cat,'texte affiché':aff,'texte de la table ou de la source':tab,'constat':constat,'proposition (avant → après)':prop,'référence':ref,'occurrences':occ})
# T1 titulaire rôle seul
for e in EV:
    if e['objet']=='titulaire': add('T1',e['événement'],'','titulaire nommé',TROMP,e['texte affiché'],'traitement : rôle seul (nom non retrouvé dans la pièce locale citée)',e['constat'],'« '+e['texte affiché'][:120]+'… » → « '+e['proposition'].split('« ')[1].rstrip(' ».')+' »','ACTEURS-PAR-EVENEMENT-QUALIFIES.csv')
# T2 mention vérifiée pour noms
nm=[o for o in AC if o['named']]
off=[o for o in nm if 'source officielle' in o['tr']]; org=[o for o in nm if 'nature de la source' in o['tr']]
add('T2','(426 blocs)','','mention de vérification des noms',TROMP,'Identité selon le dossier, vérifiée le 2026-11-27. Pas d’actualisation automatique.','Date du 27 novembre 2026 = date de saisie au registre ; contrôle du 29 novembre 2026 par programme (nom et mots de la fonction dans le même passage), 57 extraits relus ; maintien en fonction non vérifié',
    'La mention « vérifiée le 2026-11-27 » présente une date de saisie comme une vérification. Pour %d noms la source est le site de l’organisation, non une source officielle, sans que l’affichage le dise.'%len(org),
    '« Identité selon le dossier, vérifiée le 2026-11-27. » → « Nom relevé au registre le 27 novembre 2026 ; nom et fonction retrouvés sur [une source officielle | le site de l’organisation] le 29 novembre 2026 ; maintien en fonction non vérifié. » (texte par bloc dans NOMS-AFFICHES-ET-MENTION.csv)','ACTEURS-PAR-EVENEMENT-QUALIFIES.csv',len(nm))
# T3 mention vérifiée sans nom
un=[o for o in AC if not o['named'] and '2026-11-27' in o['mention']]
tv=[o for o in un if re.match(r'(?i)titulaires? (multiples )?non vérifiés?|titulaire non vérifié',o['name'])]
add('T3','(%d blocs)'%len(un),'','mention de vérification sans nom',TROMP,'titulaire non vérifié … Identité selon le dossier, vérifiée le 2026-11-27.','aucun nom au registre',
    'Pour %d blocs, l’en-tête dit « titulaire non vérifié » puis la ligne suivante dit l’identité « vérifiée » : contradiction. Pour %d autres (« non applicable », fonctions collectives), une identité est dite vérifiée alors qu’il n’y en a pas.'%(len(tv),len(un)-len(tv)),
    '« Identité selon le dossier, vérifiée le 2026-11-27. Pas d’actualisation automatique. » → supprimer la ligne quand aucun nom n’est affiché.','ACTEURS-PAR-EVENEMENT-QUALIFIES.csv',len(un))
# T4 erreurs de fond affichées
FOND=[('EVT-SAN-B1',r'4,1 en 2024, en hausse depuis 2022','Le tableau de la source donne, ligne « Rapport entre l’accessibilité des 10 % les mieux dotés et les 10 % les moins bien dotés » : 3,86 (2022), 4,07 (2023), 4,28 (2024). La note de lecture de la même source dit « 4,1 fois », ce qui correspond à 2023. Seuil de l’événement : 4,3.','« 4,1 en 2024, en hausse depuis 2022 » → « 4,28 en 2024 (3,86 en 2022, 4,07 en 2023), selon le tableau du service statistique ; la note de lecture de la même source écrit « 4,1 fois » »','preuves-v11/lot12-sante-donnees/sources/drees_apl_dixiemes.txt, lignes 6 et 21'),
 ('EVT-EMP-A5',r'Un plan de 2 400 départs annoncé chez un grand prestataire en 2026 \(E1031\)','Argument favorable : la pièce du plan de départs ne parle pas d’IA, et la direction invoque la baisse d’activité de ses clients (argument contraire affiché sur la même fiche).','Retirer l’argument, ou le reformuler : « Un plan de 2 400 départs chez un grand prestataire en 2026, motivé par la baisse d’activité de ses clients ; aucun lien avec l’IA dans la pièce. »','REEXAMEN-DES-44-ESTIMATIONS.csv'),
 ('EVP-PD3-C1',r'Premiers plans français citant l’IA','Même plan que EVT-EMP-A5 : la pièce ne parle pas d’IA.','Retirer l’argument.','REEXAMEN-DES-44-ESTIMATIONS.csv'),
 ('EVT-RES-A3',r'Hausses de 17 % et 16 % en 2022 et 2023[^.]{0,80}','La pièce (rapport du régulateur, ligne 1363) ajoute que la hausse de 2023 est « exceptionnelle » et que le volume baisse d’environ 15 % en 2024 ; l’affichage omet la baisse.','Ajouter : « puis baisse d’environ 15 % en 2024 ; la hausse de 2023 tient à des travaux, selon le régulateur ».','arcep_pns_edition2026.txt, ligne 1363'),
 ('EVT-EMP-B2',r'plus que doublé entre 2022 et 2023 \(30 puis 71\)[^.]{0,50}','La base cite un nombre d’accords ; le seuil porte sur une part d’entreprises (niveau de départ 3,4 %, chiffre attribué au ministère du Travail).','Remplacer par : « 3,4 % des entreprises de dix salariés ou plus (ministère du Travail, date non publiée) ; il faut plus que doubler pour 8 % ».','REEXAMEN-DES-44-ESTIMATIONS.csv ; cfdt_4jours.html'),
 ('EVT-IND-A2',r'Baisse en 2025 ; la fédération prévoit une hausse mondiale d’ici 2029','La pièce donne 4 500 installations en 2025 sans chiffre de 2024 : la « baisse » n’est pas établie, et le premier seuil (4 500) est le niveau actuel.','« Baisse en 2025 » → « 4 500 installations en 2025 (niveau de 2024 non relevé) ; le premier seuil revient à un maintien ».','ifr ligne 43 ; REEXAMEN-DES-44-ESTIMATIONS.csv'),
 ('EVT-FIN-C2',r'Évolution antérieure non relevée ici','La pièce (ligne 148) dit que la part de cette fraude « a doublé en quatre ans ».','« Évolution antérieure non relevée ici » → « La part de la fraude par manipulation a doublé en quatre ans selon l’observatoire ».','osmp_rapport_2025.txt, ligne 148'),
 ('EVT-RES-C1',r'20 % des postes ce qu’un même opérateur peut obtenir en premier \(février 2026\)','Précédent d’un autre domaine que les centres de données, présenté comme base de l’estimation.','Préfixer : « Dans un autre domaine, … ».','REEXAMEN-DES-44-ESTIMATIONS.csv'),
 ('EVT-EDU-C2',r'20 millions d’euros annoncés ; outil « en cours de développement » en juin 2026','Le chiffre de 20 millions ne figure pas dans la pièce citée (page d’une académie) ; il est rapporté par la presse comme un appel à projets de 2025 dont le lancement n’est pas établi. L’affichage le qualifie de « donnée observée ».','Retirer la référence REF-V-EDU-ASSIST-20M de l’affichage, ou la requalifier « annonce rapportée par la presse, non retrouvée à la source » (voir bloc A2).','REFERENCES-AU-REPERE-RELUES-280.csv'),
]
for ev,pat,constat,prop,ref in FOND:
    add('T4',ev,'','fait ou argument affiché',TROMP,extrait(ev,pat),'' ,constat,prop,ref)
add('T5','EVT-POU-A3','TH-POUVOIR-C3','état de l’événement',TROMP,'État : futur ; 55 % (35 à 70 %)','Loi n° 2026-798 du 18 août 2026, article 50 : terme porté au 31 décembre 2030, ajout de « bâtiments ou lieux ouverts au public »',
    'L’événement (« une loi pérennise la vidéoprotection algorithmique ou en étend les usages ») paraît réalisé avant l’estimation du 27 novembre 2026. Décision réservée à Clément ; signalé parce qu’un lecteur lira une probabilité sur un fait peut-être acquis.',
    'Aucune modification proposée par moi ; décision de Clément : classer ou non « constaté avant l’estimation ».','LACUNES (lot ad702c1f…), ineris_loi_2026-798.txt')
# fiches : acteurs sans désignation
for e in FI:
    if e['objet']=='acteur sans désignation': add('O1',e['événement'],e['fiche'],'acteur de fiche sans désignation',OBST,e['texte affiché'],e['texte de la table'],e['constat'],'« '+e['texte affiché']+' » → « [désignation] : '+e['texte affiché']+' » ; '+e['proposition'],'FICHES-EFFECTIVEMENT-INTEGREES.json ; FICHES-CONSOLIDEES.json')
# gabarit cassé
for lab,pat in (('vérifiée le date non renseignée','date non renseignée'),('vérifiée le Cartographie analytique','Cartographie analytique')):
    k=sum(1 for o in AC if pat in o['mention'])
    add('O2','(%d blocs)'%k,'','gabarit de mention',OBST,'Identité selon le dossier, '+lab+'…','—','Phrase cassée : le gabarit insère un texte libre à la place d’une date.','Supprimer la ligne, ou écrire « date de vérification non renseignée ».','RENDU-AFFICHE.json',k)
add('O3','(220 détails)','','historique des estimations',OBST,extrait('EVT-EMP-A8',r'rang : 1 ; date[^.]{0,200}'),'—','Les noms de champs internes (« statut_de_la_ligne », « compte_dans_une_mesure_de_reussite », « centrale_pct ») sont affichés tels quels.','Afficher une phrase : « Estimation du 27 novembre 2026 (version V11) : 15 % (5 à 25 %), confiance moyenne ; estimation de référence. »','RENDU-AFFICHE.json',220)
add('O4','(168 sections)','','formule du dossier',OBST,'3*8760*ref(\'REF-RES-DC-FR-UTIL\')/100/1000','—','Formule informatique brute dans une section repliée.','Ajouter une ligne en clair : « 3 GW × 8 760 heures × 22 % = 5,78 TWh ».','RENDU-AFFICHE.json',168)
for ev,fi,txt,c in [('EVT-POP-B2 ; EVT-POP-A3 ; EVT-POP-A1','TH-POPULATION-C2','Appui de la phrase rétablie sur l’accentuation des écarts par âge.','Phrase de travail d’édition, incompréhensible pour un lecteur.'),('EVT-ORG-A2','TH-ORGANISATIONS-C1','Classes de taille à conserver ; part parmi les utilisatrices. … (lot de recherches hors pièces, R3)','Consigne d’édition et nom de lot interne affichés.'),('EVT-ORG-B3','TH-ORGANISATIONS-C2','(lot de recherches hors pièces, R4)','Nom de lot interne affiché.')]:
    add('O5',ev,fi,'passage complémentaire',OBST,txt,'—',c,'Réécrire pour le lecteur : par ex. « Le baromètre 2026 écrit que les écarts par âge « se sont accentués avec la diffusion rapide de l’IA générative » ». Remplacer « lot de recherches hors pièces » par le nom de la source.','FICHES-EFFECTIVEMENT-INTEGREES.json')
add('O6','fiches (téléphone)','TH-LIENS-C1 et autres','mise en page sur téléphone',OBST,'capture fiche-solitude-fiche-telephone.png','—','Les blocs imbriqués réduisent la colonne de texte à environ la moitié de la largeur de l’écran.','Réduire les retraits des blocs imbriqués sous 600 px de large.','captures',1)
add('P1','TH-RESSOURCES-C1','TH-RESSOURCES-C1','remarque de relecture',PREF,'Dites « sans représentation »','—','Coquille : « Dites » pour « Dits ».','« Dites » → « Dits ».','FICHES-EFFECTIVEMENT-INTEGREES.json')
evs=sorted({e['événement'] for e in EV if e['objet']=='conséquence'})
add('P2',' ; '.join(evs),'','conséquences',PREF,'(textes de présentation)','observatoire.json (textes antérieurs)','31 libellés de conséquences sur 13 événements diffèrent du référentiel : l’affichage applique les corrections de présentation du 28 novembre (LECTURE-PRESENTATION.json), le référentiel ne les porte pas.','Mettre le référentiel à jour, pour qu’une seule version existe.','LECTURE-PRESENTATION.json',31)
for e in EV:
    if e['objet']=='titre': add('P3',e['événement'],'','titre',PREF,e['texte affiché'],e['texte de la table'],'Titre de présentation appliqué (LECTURE-PRESENTATION.json, « proposition non appliquée » dans ce fichier), différent du référentiel.','Mettre le référentiel à jour ou corriger le statut dans LECTURE-PRESENTATION.json.','LECTURE-PRESENTATION.json')
add('P4','(220 détails)','','identifiants',PREF,'… · EVT-LIE-B2','—','Les identifiants internes sont affichés dans l’en-tête des détails.','Les garder discrets (bas de page) ou les retirer.','captures',220)
with open(P+'ECARTS-RENDU-A1.csv','w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys()),delimiter=';'); w.writeheader(); w.writerows(rows)
# noms : texte proposé par bloc
NR=[]
for o in AC:
    if o['named'] and o['tr'].startswith('rôle seul'): prop='(retirer le nom : rôle seul proposé, voir T1)'
    elif o['named']:
        src='une source officielle' if 'source officielle' in o['tr'] else 'le site de l’organisation'
        prop='Nom relevé au registre le 27 novembre 2026 ; nom et fonction retrouvés sur %s le 29 novembre 2026 (contrôle par programme) ; maintien en fonction non vérifié.'%src
    else: prop='(supprimer la ligne : aucun nom affiché)'
    NR.append({'événement':o['ev'],'nom ou en-tête affiché':o['name'],'rôle':o['role'],'mention affichée':o['mention'],'traitement du nom (table)':o['tr'],'justificatif':o['just'],'mention proposée':prop})
with open(P+'NOMS-AFFICHES-ET-MENTION.csv','w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(NR[0].keys()),delimiter=';'); w.writeheader(); w.writerows(NR)
ok1=json.load(open(H+'A1/_ecarts_evenements.json',encoding='utf-8'))['ok']; ok2=json.load(open(H+'A1/_ecarts_fiches.json',encoding='utf-8'))['ok']
C=[{'contrôle':k,'concordances':v,'table':'observatoire.json'} for k,v in ok1.items() if k!='mention vérifiée le']+[{'contrôle':'fiches : '+k,'concordances':v,'table':'FICHES-EFFECTIVEMENT-INTEGREES.json'} for k,v in ok2.items()]
C.append({'contrôle':'fiches : passages complémentaires (4 passages, 6 affichages)','concordances':6,'table':'FICHES-EFFECTIVEMENT-INTEGREES.json'})
C.append({'contrôle':'noms ramenés au rôle seul et effectivement non affichés','concordances':30,'table':'ACTEURS-PAR-EVENEMENT-QUALIFIES.csv'})
with open(P+'CONTROLES-CONCORDANTS.csv','w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(C[0].keys()),delimiter=';'); w.writeheader(); w.writerows(C)
print(len(rows),collections.Counter((r['type'],r['catégorie']) for r in rows)); print(len(NR))
