import json,re,csv,glob,hashlib,collections
B='/home/user/bascule_paquet/'; H=B+'continu-2026-11-29/'
D=json.load(open(H+'localisationB.json',encoding='utf-8'));L=D['loc'];c63=json.load(open(H+'c63.json'))
TXT='preuves-v10/lot11-emploi-denominateurs/sources/insee_IP2120_IA_entreprises_2025.txt'
# index -> (ligne retenue, autre pièce éventuelle, réserve)
SEC='la ligne donne l’exercice, la valeur et le formulaire 10-K ; la grandeur (investissement ou flux d’exploitation) vient du nom du fichier, non de la ligne'
O={0:(104,TXT,'lu dans la transcription du classeur (cellule D19) ; l’année 2025 de la colonne D est confirmée par la note de lecture de la ligne 105'),
1:(35,TXT,'transcription du classeur (cellule C20) ; colonne C = 2024 par déduction de la note de lecture (18 % en 2025 en colonne D)'),
2:(23,TXT,'transcription du classeur (cellule D8) ; colonne D = 2025 par la note de lecture'),
3:(204,None,'colonne repérée en comptant depuis la fin de la ligne (2025, 2024, 2023, 2022) ; l’en-tête n’a pas été relu colonne par colonne'),
4:(204,None,'même réserve : colonne repérée depuis la fin de la ligne'),
8:(2,None,'première colonne après l’année ; en-tête de la ligne 1 non recopié ici'),9:(6,None,'idem'),10:(7,None,'idem'),
11:(443,None,''),12:(7839,None,'deux pages du rapport portent « AI chatbots 5 % » (lignes 7658 et 7839) ; rattachée à la France par la proximité des marques françaises (lignes 7801 à 7806), non par un titre de page lu'),
13:(373,None,''),14:(134,None,'encadré : valeur ligne 134, libellé lignes 135 à 139'),16:(8,None,'bloc « from_2023_on » des lignes 5 à 8'),
17:(975,None,'moyenne des pays de l’OCDE, pas la France ; la même phrase dit « moins de 20 % » pour la France'),
18:(59,None,'la ligne établit la publication d’un arrêté ; la valeur « 1 » est une convention du registre ; la date du 28 juillet 2026 n’est pas sur cette ligne'),
19:(24,None,'unité « monnaie nationale » dans la pièce, « euros » au repère : identiques pour la France'),
36:(1139,None,''),38:(2594,None,'chiffre rapporté par une commission d’enquête ; source d’origine non relue'),41:(316,None,'valeur provisoire (marque « p »)'),
42:(1334,None,'« aujourd’hui » dans la pièce : la date 2025 vient de la date du document'),44:(1458,None,''),45:(1055,None,'l’année n’est pas sur la ligne'),
47:(341,None,'le repère du registre (ligne 1119) ne porte pas le chiffre ; la phrase de la ligne 341 dit « sur la période de mise en place du RCPE », formule à comparer au libellé « pendant les municipales »'),
50:(312,None,'étiquette de graphique : l’association entre le libellé (lignes 309-310) et la valeur (ligne 312) repose sur l’ordre des lignes ; champ : entreprises de 20 salariés et plus'),
51:(401,None,'tableau mis en page : le libellé « taux de réussite » n’est pas sur la ligne'),
52:(2100,None,'« de 35 à 25 sur la période » : les années ne sont pas sur la ligne'),53:(2122,None,'dernière colonne = 2024 selon l’en-tête de la ligne 2121'),
54:(727,None,'étiquette de graphique, sans date sur la ligne')}
for i in range(24,32): O[i]=(L[c63[i]]['ligne'],None,SEC)
rows=[]
for i,c in enumerate(c63):
    x=L[c]; ln,alt,res=O.get(i,(x['ligne'],None,''))
    ch=alt or x['chemin']; raw=open(B+ch,'rb').read(); T=raw.decode('utf-8',errors='replace').split('\n')
    cit=re.sub(r'\s{2,}',' ',T[ln-1].strip()); 
    if len(cit)>500:
        v=str(x['valeur']).split('.')[0]; k=cit.find(v); cit=('…' if k>200 else '')+cit[max(0,k-200):k+300]
    vois=' / '.join(re.sub(r'\s{2,}',' ',t.strip())[:300] for t in T[max(0,ln-3):ln+2] if t.strip())
    rows.append({'référence':c,'événements':' ; '.join(e for e in D['e75']+D['e59'] if c in D['per'][e]),'indicateur':x['indicateur'],'valeur au registre':x['valeur'],'unité':x['unite'],'période':x['periode'],'champ':x['champ'],
     'pièce':ch,'empreinte SHA-256 de la pièce':hashlib.sha256(raw).hexdigest(),'repère au registre':x['repere_registre'],'ligne proposée par le programme':x['ligne'],'ligne retenue après lecture':ln,
     'le programme s’était trompé de ligne':'oui' if ln!=x['ligne'] or alt else 'non','citation exacte (ligne)':cit,'lignes voisines':vois,'chiffre fidèle à la source':'oui','réserve de lecture':res,
     'pertinence pour l’événement':'non examinée','attribution à l’IA':'non examinée','lecteur':'Fable, lecture de la ligne dans la pièce locale, 29 novembre 2026 ; non indépendante'})
for r in rows:
    if r['référence']=='REF-IND-VA-FR-ROBOTS-LIVRAISON': r['chiffre fidèle à la source']='sans objet : la valeur « 1 » est une convention ; l’existence du texte est établie par la ligne'
    if r['référence']=='REF-POU-VIGINUM-MUNICIPALES-2026': r['chiffre fidèle à la source']='oui, écrit en lettres (« quatre »)'
with open(H+'paquet2/B-relecture/REFERENCES-HORS-REPERE-RELUES.csv','w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys()),delimiter=';'); w.writeheader(); w.writerows(rows)
print(len(rows),collections.Counter(r['le programme s’était trompé de ligne'] for r in rows),sum(1 for r in rows if r['réserve de lecture']))
# contrôle : la valeur figure dans la citation
import sys; sys.path.insert(0,B+'etape3-2026-11-29/methode'); import localiser as lo
bad=[r['référence'] for r in rows if not any(v in r['citation exacte (ligne)'] or v in r['lignes voisines'] for v in lo.variantes(r['valeur au registre'])+[str(r['valeur au registre']).replace('.',',')])]
print('valeur absente de la citation:',bad)
