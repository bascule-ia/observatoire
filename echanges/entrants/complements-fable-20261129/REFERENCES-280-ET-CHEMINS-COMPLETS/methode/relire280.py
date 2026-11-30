import sys,re,csv,hashlib,collections
H='/home/user/bascule_paquet/continu-2026-11-29/'; sys.path.insert(0,H); import voirB as v
B=v.B; L=v.L; c=v.c280; D=v.D; lo=v.lo
TXT='preuves-v10/lot11-emploi-denominateurs/sources/insee_IP2120_IA_entreprises_2025.txt'
LG={0:(35,TXT),1:204,7:197,4:1623,5:2225,6:781,13:874,42:7868,66:378,67:1936,97:144,182:2984,183:2984,222:115,236:1541,179:109,223:476}
CONV='valeur conventionnelle du registre (comptage d’un acte ou d’une étape) : la ligne établit le fait, pas un chiffre'
RES={0:'lu dans la transcription du classeur (cellule B20) ; colonne B = 2023 par déduction',1:'dernière colonne de la ligne ; en-tête non relu colonne par colonne',7:'dernière colonne de la ligne ; en-tête non relu colonne par colonne',
13:'le repère du registre renvoyait à une preuve du socle ; phrase retrouvée par recherche',17:'point de départ d’un modèle, pas une mesure',24:'étiquette de graphique',25:'étiquette de graphique',27:'ligne de tableau : dernière colonne supposée être 2024',28:'ligne de tableau',
42:'page France retrouvée par recherche ; le programme avait pris « 29 marchés » dans une autre phrase',44:'la pièce dit « d’après la presse » : chiffre de seconde main',59:CONV,70:CONV,72:CONV,111:CONV,187:CONV,261:CONV,
66:'colonnes entremêlées : la ligne porte aussi « En France en 2023-2024 » ; l’année 2025-2026 du registre n’est pas établie par cette ligne',67:'le programme avait pris un numéro de page du sommaire ; phrase retrouvée par recherche',
91:'ligne de tableau « 30 17 13 57 % » : l’intitulé des colonnes n’est pas sur la ligne',97:'le programme avait pris un numéro de page du sommaire ; « autour de 15 % »',118:'ligne de tableau sans intitulé de colonne',
160:'ligne de tableau ; confirmé par la phrase de la ligne 127 (« 1 519 euros net par mois (1er décile, D1) »)',161:'ligne de tableau, troisième colonne par analogie avec D1',164:'ligne de tableau, troisième colonne par analogie avec D1',
179:'article de presse (« jusqu’en 2027 ») ; la décision du Conseil constitutionnel citée par V-POU-VSA-2030 dit « 31 décembre 2030 » : les deux références se contredisent sur le terme',
182:'le programme avait pris une autre ligne ; « moins de 1 % »',183:'le programme avait pris « 20 milliards » ; « environ 20 % »',202:'colonnes entremêlées',204:'valeur provisoire (« p »)',
222:'écrit en lettres : « un facteur cinq »',223:'dernière colonne de la ligne France ; en-tête non relu',232:'ligne de tableau : l’intitulé des colonnes n’est pas sur la ligne',236:'le programme avait pris un en-tête de tableau ; « exceed $2 trillion » : c’est un minimum',
239:'ligne de tableau',241:'dernière valeur d’une série ; l’année vient de l’en-tête',258:'la pièce dit « a chuté d’un tiers » : le « 33 % » du registre est une conversion',89:'même ligne que REF-IND-HUMANOIDES-VENTES-MONDE-2025 : deux codes pour une même donnée',
199:'même ligne que REF-POU-USAGEIA-EUROSTAT-TOTAL-2025 : deux codes pour une même donnée',200:'même ligne que REF-POU-USAGEIA-EUROSTAT-65-74-2025 : deux codes pour une même donnée',219:'valeur 0 déduite de « no novel AI-discovered… » : absence constatée par les auteurs à leur date',
139:'la pièce porte 0.0, valeur provisoire',237:'« exceed $1 trillion » : c’est un minimum',176:'« moins de 5 % » : c’est une borne',255:'« less than 1% » : c’est une borne',272:'« Nearly 20 % », Union européenne'}
NONTR={71:'« 20 millions » ne figure nulle part dans la pièce citée'}
rows=[]
for i,code in enumerate(c):
    x=L[code]; ch=x['chemin']; ln=x['ligne']
    if i in LG:
        g=LG[i]; ln,ch=(g if isinstance(g,tuple) else (g,ch))
    raw=open(B+ch,'rb').read(); T=raw.decode('utf-8',errors='replace').split('\n')
    if i==258:
        t=T[0]; k=t.find('a chuté d’un tiers'); k=k if k>=0 else t.find('chuté d'); cit=t[max(0,k-250):k+250]; ln=1
    else:
        t=re.sub(r'\s{2,}',' ',T[ln-1].strip()); cit=t
        if len(t)>520:
            k=-1
            for vv in lo.variantes(x['valeur']):
                k=t.find(vv)
                if k>=0: break
            if i==222: k=t.find('facteur cinq')
            cit=('…' if k>260 else '')+t[max(0,k-260):k+260]
    ok=i not in NONTR
    rows.append({'référence':code,'événements':' ; '.join(e for e in D['e75']+D['e59'] if code in D['per'][e]),'indicateur':x['indicateur'],'valeur au registre':x['valeur'],'unité':x['unite'],'période':x['periode'],'champ':x['champ'],
     'pièce':ch,'empreinte SHA-256 de la pièce':hashlib.sha256(raw).hexdigest(),'repère au registre':x['repere_registre'],'ligne proposée par le programme':x['ligne'],'ligne retenue après lecture':ln if ok else '',
     'le programme s’était trompé de ligne':'oui' if (i in LG or i in NONTR) else 'non','citation exacte':cit if ok else '','chiffre fidèle à la source':'oui' if ok else 'non : '+NONTR[i],'réserve de lecture':RES.get(i,''),
     'pertinence pour l’événement':'non examinée','attribution à l’IA':'non examinée','lecteur':'Fable, ligne lue dans la pièce locale, 29 novembre 2026 ; non indépendante'})
with open(H+'paquet4/B-relecture/REFERENCES-AU-REPERE-RELUES-280.csv','w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys()),delimiter=';'); w.writeheader(); w.writerows(rows)
print(len(rows),collections.Counter(r['le programme s’était trompé de ligne'] for r in rows),collections.Counter(r['chiffre fidèle à la source'][:3] for r in rows),sum(1 for r in rows if r['réserve de lecture']))
bad=[]
for i,r in enumerate(rows):
    if not r['citation exacte']: continue
    V=lo.variantes(r['valeur au registre'])+[str(r['valeur au registre']).replace('.',','),str(r['valeur au registre']).replace(' ','')]
    if not any(vv in r['citation exacte'] or vv in r['citation exacte'].replace(' ','').replace(' ','').replace('\xa0','') for vv in V): bad.append((i,r['référence'][4:],r['valeur au registre'],r['citation exacte'][:90]))
for b in bad: print(b)
