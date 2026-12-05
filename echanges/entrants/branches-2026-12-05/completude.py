"""Complétude des branches (repris de /tmp/bascule-cadrage/completude.py du 5/12, 7 h) : écrit completude_apres.csv à partir de dist/explorateur-horizontal-data.json.
sans_pos_mesuree / sans_neg_mesuree : sans conséquence autre que « non mesuré » ; sans_lien_veille : aucun document de veille relié."""
import json,csv,collections,sys
import os
B=os.path.abspath(os.path.dirname(__file__)+'/../../../dist')+'/'
OUT=os.path.dirname(os.path.abspath(__file__))+'/completude_apres.csv'
X=B+'exports-v13/'
def rd(f): return list(csv.DictReader(open(X+f,encoding='utf-8-sig'),delimiter=';'))
d=json.load(open(B+'explorateur-horizontal-data.json'))
EV=d['ev']
evs=rd('evenements.csv'); evcsv={e['evenement']:e for e in evs}
imp=collections.Counter(r['evenement'] for r in rd('impacts_chiffres.csv'))
src=collections.Counter(r['evenement'] for r in rd('evenement_sources.csv'))
act=collections.Counter(r['evenement'] for r in rd('evenement_acteurs.csv'))
cons=collections.defaultdict(set)
for r in rd('consequences.csv'): cons[r['evenement']].add(r['sens'])
reex=set(r['evenement'] for r in rd('estimations_reexaminees.csv'))
statut_reex=set(e['evenement'] for e in evs if 'réexamen' in (e.get('statut_decrit','')+e.get('confiance','')+e.get('signaux_de_revision','')).lower())
def flags(eid):
    e=EV[eid]; c=evcsv.get(eid,{})
    return {
     'sans_proba': e['p'] is None,
     'sans_source': len(e['src'])==0,
     'sans_pos': len(e['pos'])==0,
     'sans_neg': len(e['neg'])==0,
     'sans_pos_mesuree': not any(not str(c.get('t','')).startswith('Non mesuré') for c in e['pos']),
     'sans_neg_mesuree': not any(not str(c.get('t','')).startswith('Non mesuré') for c in e['neg']),
     'sans_lien_veille': len(e.get('vei') or [])==0,
     'sans_ampleur': len(e['gr'])==0,
     'sans_acteur': len(e['act'])==0,
     'sans_attr': (e.get('attr') or '').strip() in ('','Sans objet.','non mesuré','Non mesuré.') ,
     'conf_faible': e.get('cf')=='faible',
    }
allf={k:flags(k) for k in EV}

keys=list(next(iter(allf.values())).keys())
def row(name,evlist):
    evlist=[e for e in dict.fromkeys(evlist) if e in EV]
    n=len(evlist); c={k:sum(allf[e][k] for e in evlist) for k in keys}
    score=sum(c[k] for k in ['sans_proba','sans_source','sans_pos','sans_neg','sans_ampleur','sans_acteur'])/(6*n) if n else 0
    return name,n,c,score
# global
print('GLOBAL',row('tous',list(EV)))
print('CSV: evt sans ligne impacts_chiffres',sum(1 for e in EV if imp[e]==0),'sans evenement_sources',sum(1 for e in EV if src[e]==0),'sans evenement_acteurs',sum(1 for e in EV if act[e]==0),'sans conséquence P',sum(1 for e in EV if 'positif' not in ' '.join(cons[e]) and 'pos' not in ' '.join(cons[e])), 'sens', collections.Counter(s for v in cons.values() for s in v))
out=[]
# FN: events = rep of practices + events in chem of practices
for f in d['fn']:
    evl=[]
    for p in f['pr']:
        evl+= [r['e'] for r in p['rep']]
        for ch in p['ch']:
            evl+= d['chem'].get(ch,{}).get('ev',[])
    out.append(('FN',)+row(f['id']+' '+f['t'],evl))
for c in d['cq']:
    out.append(('CQ',)+row(c['id']+' '+c['t'],c['ev']))
th=collections.defaultdict(list)
for r in rd('lecture_thematique.csv'): th[r['thematique']+' '+r['titre_thematique']].append(r['evenement'])
for k,v in th.items(): out.append(('TH',)+row(k,v))
pref=collections.defaultdict(list)
for e in EV: pref[e.split('-')[0]+'-'+(e.split('-')[1] if e.startswith('EVT') else 'pratique')].append(e)
for k,v in pref.items(): out.append(('PREFIX',)+row(k,v))
w=csv.writer(open(OUT,'w',newline=''),delimiter=';')
w.writerow(['type','branche','n_evt']+keys+['score_incompletude'])
for t,name,n,c,s in sorted(out,key=lambda x:(x[0],-x[4])):
    w.writerow([t,name,n]+[c[k] for k in keys]+[round(s,3)])
    print(f"{t:6} {name[:45]:45} n={n:3} " + ' '.join(f"{k[5:]}={c[k]}" for k in keys)+f" score={s:.2f}")
