import json,csv,re,collections
B='/home/user/bascule_paquet/'; H=B+'opus-2026-11-29/'
O=json.load(open(H+'recu/referentiel/observatoire.json',encoding='utf-8'))['evenements']
RG={r['code']:r for r in json.load(open(B+'etape3-2026-11-29/recu/REFERENCES-DES-GRANDEURS.json',encoding='utf-8'))}
CIT={}
for f in ['REFERENCES-AU-REPERE-RELUES-280.csv','REFERENCES-NON-LOCALISEES-RESOLUES-38.csv','REFERENCES-OUVERTES-RESOLUES-13.csv','REFERENCES-HORS-REPERE-RELUES.csv']:
    for x in csv.DictReader(open(H+'recu/references/'+f,encoding='utf-8'),delimiter=';'):
        c=x.get('citation exacte') or x.get('citation exacte (ligne)') or x.get('citation ou calcul') or ''
        CIT[x['référence']]=(c,f,x.get('pièce',''),x.get('chiffre fidèle à la source',''))
use=collections.defaultdict(list)
for k,e in O.items():
    s=json.dumps(e,ensure_ascii=False)
    cb=(e.get('ampleur_si_l_evenement_survient') or {}).get('combien') or []
    card=set(re.findall(r"REF-[A-Za-z0-9_.\-]+",json.dumps(cb[0],ensure_ascii=False))) if cb else set()
    formu=set(re.findall(r"REF-[A-Za-z0-9_.\-]+",json.dumps(cb,ensure_ascii=False)))
    for c in set(re.findall(r"REF-[A-Za-z0-9_.\-]+",s)):
        if c in CIT: use[c].append((k,'carte' if c in card else 'calcul d’ampleur' if c in formu else 'autre mention'))
rows=[]
for c in CIT:
    r=RG[c]
    for ev,role in use[c] or [('(aucun événement trouvé)','')]:
        e=O.get(ev,{}); D=e.get('definition',{})
        rows.append(dict(ref=c,ev=ev,role=role,ind=r['indicateur'],val=r['valeur'],unite=r['unite'],per=r['date_ou_periode'],terr=r.get('territoire',''),champ=r.get('population_et_champ',''),nature=r.get('nature',''),lim=r.get('limite',''),
            evdef=D.get('evenement',''),evpop=D.get('population',''),evterr=D.get('territoire',''),evseuil=D.get('seuil',''),evech=D.get('echeance',''),cit=CIT[c][0],fic=CIT[c][1],piece=CIT[c][2],fidele=CIT[c][3]))
json.dump(rows,open(H+'A2/travail/couples.json','w',encoding='utf-8'),ensure_ascii=False)
print(len(rows),collections.Counter(r['role'] for r in rows),len({r['ref'] for r in rows}))
