import json,csv,collections
H='/home/user/bascule_paquet/continu-2026-11-29/'; OUT=H+'paquet/B-consequences/'
D=json.load(open(H+'localisationB.json',encoding='utf-8')); L=D['loc']
def ecrire(nom,rows):
    with open(OUT+nom,'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys()),delimiter=';'); w.writeheader(); w.writerows(rows)
rows=[];pe=[]
for grp,evs in (('75 événements de l’étape 2',D['e75']),('59 événements portés par les 39 fiches',D['e59'])):
    for e in evs:
        cs=D['per'][e]; c=collections.Counter()
        for code in cs:
            x=L[code]; et=x['etat']; c[et]+=1
            rows.append({'groupe':grp,'événement':e,'référence':code,'indicateur':x['indicateur'],'valeur':x['valeur'],'unité':x['unite'],'période':x['periode'],'champ':x['champ'],'nature au registre':x['nature'],
              'pièce':x.get('chemin') or x.get('fichier',''),'empreinte SHA-256 de la pièce':x.get('sha',''),'repère au registre':x['repere_registre'],'ligne retrouvée':x.get('ligne',''),
              'citation (ligne)':(x.get('texte') or '')[:700],'lignes voisines':(x.get('contexte') or '')[:1200],'occurrences de la valeur dans la pièce':x.get('occurrences',''),
              'passage retrouvé':{'valeur retrouvée':'oui, par programme, à la ligne du repère','valeur retrouvée à une autre ligne que le repère':'oui, par programme, à une autre ligne que le repère : risque de faux positif','valeur non retrouvée dans la pièce':'non','pièce absente':'non : pièce absente du corpus local'}[et],
              'sens vérifié dans la source':'non : aucune relecture humaine de la ligne dans ce lot','pertinence pour l’événement':'non examinée','attribution à l’IA':'non examinée','limite (registre)':x.get('limite','')})
        pe.append({'groupe':grp,'événement':e,'références citées':len(cs),'retrouvées à la ligne du repère':c['valeur retrouvée'],'retrouvées ailleurs':c['valeur retrouvée à une autre ligne que le repère'],
                   'non retrouvées':c['valeur non retrouvée dans la pièce'],'pièce absente':c['pièce absente'],'état':'aucune référence numérique citée' if not cs else 'localisation automatique faite ; sens non vérifié'})
ecrire('REFERENCES-LOCALISEES-134-EVENEMENTS.csv',rows); ecrire('LOCALISATION-PAR-EVENEMENT.csv',pe)
print(len(rows),len(pe),collections.Counter(r['passage retrouvé'][:30] for r in rows if r['groupe'].startswith('75')))
