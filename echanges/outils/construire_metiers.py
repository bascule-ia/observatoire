import json,sys,openpyxl,collections
ilo,esco,out=sys.argv[1:4]  # argv[4] : dist/data/scenarios.json ; argv[5] : table ESCO–O*NET (CSV) ; argv[6] : job_exposure.csv d'Anthropic
FN={}
def m(fn,*codes):
    for c in codes: FN[c]=fn
m('FN-DIRECTION','1112','1114','1120','1213','2421')
m('FN-FINANCE-COMPTA','1211','2411','2412','2413','3311','3312','3313','3315','4311','4312')
m('FN-RH','1212','2423','2424','3333','4313','4416')
m('FN-COMMERCIAL','1221','2433','2434','3321','3322','5242','5243','5244')
m('FN-MARKETING','1222','2431','2432')
m('FN-ACHATS','3323','3324')
m('FN-PRODUCTION','1321','2141','3122','4322','7543')
m('FN-LOGISTIQUE','1324','3331','4321','4323','8322','8331','8332','9321','9333')
m('FN-SERVICE-CLIENT','4222','4223','4225','4229')
m('FN-INFORMATIQUE','1330','2511','2512','2513','2514','2519','2521','2522','2523','2529','3511','3512','3513','3514')
m('FN-JURIDIQUE','2611','2612','2619','3342','3411')
m('FN-ADMINISTRATION','1219','3341','3343','3344','4110','4120','4131','4132','4226','4412','4415','4419')
m('FN-COMMERCIAL','3334','3339')
m('FN-MARKETING','4227')
# Relecture du 15 décembre 2026 (métiers des prospects) : bureau d'études et méthodes, santé au travail,
# directions d'établissements sanitaires et sociaux, administration publique.
m('FN-PRODUCTION','1223','2144','3115','3118')
m('FN-RH','2263')
m('FN-DIRECTION','1342','1343','1344')
m('FN-ADMINISTRATION','2422')

# Scénarios du référentiel rapprochés des groupes de métiers (proposition Bascule IA, à relire).
# Clé : début du code CITP-08 (1, 2 ou 3 chiffres) ; le préfixe le plus long l'emporte.
SCM={
 '0':['SC-069'],
 '1':['SC-023','SC-107'],
 '21':['SC-081','SC-083'],'22':['SC-035','SC-036'],'23':['SC-080','SC-128'],
 '24':['SC-021','SC-023'],'241':['SC-108','SC-021'],'25':['SC-008','SC-027'],
 '26':['SC-021'],'261':['SC-021','SC-029'],'264':['SC-113','SC-078'],'263':['SC-076'],
 '31':['SC-043','SC-081'],'32':['SC-035','SC-041'],'33':['SC-021','SC-110'],'331':['SC-108'],'35':['SC-008','SC-026'],
 '4':['SC-112','SC-122'],
 '51':['SC-041','SC-050'],'52':['SC-110','SC-029'],'53':['SC-041','SC-076'],'54':['SC-067'],
 '6':['SC-049','SC-085'],
 '71':['SC-048','SC-050'],'72':['SC-042','SC-043'],'73':['SC-045','SC-042'],'74':['SC-042','SC-050'],'75':['SC-043','SC-085'],
 '81':['SC-043','SC-044'],'82':['SC-043','SC-041'],'83':['SC-047','SC-046'],
 '91':['SC-041','SC-050'],'92':['SC-049'],'93':['SC-046','SC-048'],'94':['SC-041'],'95':['SC-050'],'96':['SC-050'],
}
# Relecture du 2 décembre 2026 : corrections des rapprochements trop larges.
SCM.update({
 '111':['SC-130','SC-104'],'2161':['SC-048'],'2162':['SC-048'],'2164':['SC-048'],'2165':['SC-048'],'2163':['SC-021'],'2166':['SC-021'],
 '2422':['SC-104','SC-130'],'2424':['SC-080','SC-021'],'2621':['SC-078'],'2622':['SC-078'],
 '2631':['SC-101','SC-013'],'2632':['SC-130'],'2633':['SC-130'],'2634':['SC-076'],'2635':['SC-076'],'2636':[],
 '2643':['SC-122'],'265':[],'2656':['SC-113','SC-078'],
 '313':['SC-043'],'314':['SC-049'],'315':['SC-047'],'32':['SC-035','SC-036'],'3258':['SC-035','SC-047'],
 '3314':['SC-021'],'3333':['SC-112','SC-102'],'334':['SC-112','SC-122'],'335':['SC-021'],'3355':['SC-067'],
 '3412':['SC-076'],'3434':['SC-041','SC-050'],'352':[],
 '421':['SC-108','SC-112'],'5165':['SC-047'],'52':['SC-110'],'5241':[],'531':['SC-080','SC-041'],'5411':[],
 '752':['SC-043','SC-042'],'753':['SC-043','SC-042'],'754':['SC-042'],'961':['SC-057','SC-050'],'9621':['SC-046'],
})
# Relecture du 15 décembre 2026 : scénarios propres aux groupes des métiers des prospects (proposition, à relire).
SCM.update({
 '1223':['SC-139','SC-141','SC-023','SC-107'],'2144':['SC-139','SC-141','SC-081','SC-083'],
 '3115':['SC-139','SC-141','SC-043'],'3118':['SC-139','SC-141','SC-043'],'7214':['SC-042','SC-043','SC-141'],'7215':['SC-042','SC-043','SC-141'],
 '2212':['SC-035','SC-036','SC-142','SC-137'],'2221':['SC-035','SC-142','SC-137'],'3256':['SC-035','SC-122','SC-112'],
 '2263':['SC-142','SC-137','SC-076','SC-126'],'2634':['SC-076','SC-075','SC-142'],
 '2635':['SC-076','SC-142','SC-104','SC-130'],'3412':['SC-076','SC-142','SC-104'],
 '1342':['SC-023','SC-107','SC-142'],'1343':['SC-023','SC-107','SC-142','SC-071'],'1344':['SC-023','SC-107','SC-142','SC-104'],
 '2114':['SC-081','SC-088','SC-141','SC-083'],'2133':['SC-086','SC-088','SC-081','SC-141'],
 '2422':['SC-104','SC-130','SC-137','SC-107'],'2132':['SC-049','SC-085','SC-081'],
})
GENERAL=['SC-117','SC-129','SC-134']
# Enjeu (famille de conséquences du site) par lequel poursuivre la ligne pour un métier non relié aux 12 fonctions.
CQM={'22':'CQ-SANTE','32':'CQ-SANTE','53':'CQ-SANTE','23':'CQ-EDUCATION','21':'CQ-SCIENCES','264':'CQ-POUVOIR','54':'CQ-POUVOIR',
 '6':'CQ-INDUSTRIE','7':'CQ-INDUSTRIE','8':'CQ-INDUSTRIE','93':'CQ-INDUSTRIE','52':'CQ-SERVICES','51':'CQ-SERVICES','42':'CQ-SERVICES'}
CQM.update({'1341':'CQ-EDUCATION','1342':'CQ-SANTE','1343':'CQ-SANTE','1345':'CQ-EDUCATION','2634':'CQ-SANTE','2635':'CQ-LIENS','2636':'CQ-LIENS',
 '3412':'CQ-LIENS','3355':'CQ-POUVOIR','3353':'CQ-SERVICES','3354':'CQ-SERVICES','311':'CQ-INDUSTRIE','312':'CQ-INDUSTRIE','313':'CQ-INDUSTRIE',
 '531':'CQ-EDUCATION','5411':None,'2643':None,'0':'CQ-POUVOIR','92':'CQ-INDUSTRIE','94':'CQ-SERVICES'})
def cqm(c):
    for n in (4,3,2,1):
        if c[:n] in CQM: return CQM[c[:n]]
    return None
def scm(c):
    for n in (4,3,2,1):
        if c[:n] in SCM: return SCM[c[:n]]
    return []
wb=openpyxl.load_workbook(ilo,read_only=True);rows=list(wb.active.iter_rows(values_only=True));h=rows[0];ix={k:i for i,k in enumerate(h)}
G={};taches=collections.defaultdict(list)
for r in rows[1:]:
    c=str(r[ix['ISCO_08']]);taches[c].append(r[ix['score_2025']])
    G[c]={'s':round(r[ix['mean_score_2025']],2),'sd':round(r[ix['SD_2025']],2),'gr':r[ix['potential25']]}
GR={'Not Exposed':0,'Minimal Exposure':1,'Exposed: Gradient 1':2,'Exposed: Gradient 2':3,'Exposed: Gradient 3':4,'Exposed: Gradient 4':5}
E=json.load(open(esco))
# Usage observé de Claude (Anthropic Economic Index, mars 2026), métiers américains SOC → métiers ESCO
# par la table officielle ESCO–O*NET (ESCO et ministère du Travail américain, 2022). Priorité aux correspondances exactes, puis proches, puis plus larges ou plus étroites (signalées).
AEI={}
if len(sys.argv)>6:
    import csv
    obs={r['occ_code']:float(r['observed_exposure']) for r in csv.DictReader(open(sys.argv[6],encoding='utf-8'))}
    rows=list(csv.reader(open(sys.argv[5],encoding='utf-8-sig')))
    i=next(k for k,r in enumerate(rows) if r and r[0]=='O*NET Id')
    par=collections.defaultdict(lambda:collections.defaultdict(list))
    for r in rows[i+1:]:
        if len(r)<7 or r[6] not in ('exactMatch','closeMatch','broadMatch','narrowMatch'): continue
        soc=r[0][:7]
        if soc in obs: par[r[3]][r[6]].append(obs[soc])
    for u,d in par.items():
        k=next(x for x in ('exactMatch','closeMatch','broadMatch','narrowMatch') if d.get(x));v=d[k]
        AEI[u]=[round(sum(v)/len(v),2),{'exactMatch':'e','closeMatch':'p'}.get(k,'l')]
g={};M=[]
for c,v in G.items():
    t=taches[c];g[c]={'fr':E[c]['fr'],'s':v['s'],'sd':v['sd'],'gr':GR[v['gr']],'n':len(t),'h':sum(x>=0.5 for x in t)}
    if c in FN: g[c]['fn']=FN[c]
    if scm(c): g[c]['sc']=scm(c)
    if cqm(c): g[c]['cq']=cqm(c)
    vus=set()
    for u,n in sorted([[None,E[c]['fr']]]+[x if isinstance(x,list) else [None,x] for x in E[c]['metiers']],key=lambda x:x[1]):
        if n in vus: continue
        vus.add(n);a=AEI.get(u)
        M.append([n,c]+([a[0],a[1]] if a else ([None,'g'] if u is None else [])))
meta={'date':'2026-12-01','sources':{
 'oit':'Gmyrek P., Berg J. et al., 2025, Generative AI and Jobs: A Refined Global Index of Occupational Exposure, ILO Working Paper 140, © OIT, CC BY 4.0, https://doi.org/10.54394/HETP0387 ; scores : https://github.com/pgmyrek/2025_GenAI_scores_ISCO08',
 'esco':'ESCO, Commission européenne (classification européenne des aptitudes, compétences, certifications et professions), libellés français, API https://ec.europa.eu/esco/api, réutilisation libre avec mention de la source',
 'anthropic':'Anthropic, Massenkoff et McCrory, Labor market impacts (Economic Index), 5 mars 2026, https://www.anthropic.com/research/labor-market-impacts ; données : https://huggingface.co/datasets/Anthropic/EconomicIndex (labor_market_impacts/job_exposure.csv), CC BY',
 'passage':'Table ESCO–O*NET, ESCO et U.S. Department of Labor, version 1, septembre 2022, https://esco.ec.europa.eu/en/use-esco/other-crosswalks',
 'rapprochement':'Rapprochement entre groupes de métiers et les 12 fonctions du site : proposé par Bascule IA, à relire'},
 'avertissement':'Adaptation de travaux de l’OIT (traduction et regroupement). Elle n’a pas été préparée, relue ni approuvée par l’OIT.'}
SC=json.load(open(sys.argv[4]))['entries'];T={e['id']:(e.get('title_fr') or e['title']) for e in SC}
used=set(GENERAL)|{x for v in g.values() for x in v.get('sc',[])}
assert used<=set(T),used-set(T)
E2={e['id']:e for e in SC}
def resume(k):
    e=E2[k];h=e.get('horizon') or {};pr=e.get('probability') or {};ps=(e.get('primary_sources') or [{}])[0]
    ech=str(h.get('median') or '') or ('–'.join(str(x) for x in (h.get('earliest'),h.get('latest')) if x))
    r={'t':T[k],'dit':h.get('as_stated'),'par':e.get('reference_lead'),'ech':ech.replace('.0','')}
    if pr and pr.get('as_stated'): r['p']=pr['as_stated']+' : '+(pr.get('event') or '')+' ('+(pr.get('stated_by') or '')+')'
    if ps: r['ref']={'t':ps.get('title'),'a':ps.get('author'),'d':ps.get('date'),'u':ps.get('url')}
    return r
meta['sc']={k:resume(k) for k in sorted(used)};meta['general']=GENERAL
meta['sources']['scenarios']='Rapprochement entre groupes de métiers et scénarios du référentiel : proposé par Bascule IA, à relire'
json.dump({'meta':meta,'g':g,'m':M},open(out,'w'),ensure_ascii=False,separators=(',',':'))
print(len(g),len(M),sum('fn' in x for x in g.values()),set(FN)-set(G))
