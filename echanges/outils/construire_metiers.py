import json,sys,openpyxl,collections
ilo,esco,out=sys.argv[1:4]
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
m('FN-ADMINISTRATION','1219','3341','3343','4110','4120','4131','4132','4226','4415','4419')
for c in [x for x in list(FN)]: pass
wb=openpyxl.load_workbook(ilo,read_only=True);rows=list(wb.active.iter_rows(values_only=True));h=rows[0];ix={k:i for i,k in enumerate(h)}
G={};taches=collections.defaultdict(list)
for r in rows[1:]:
    c=str(r[ix['ISCO_08']]);taches[c].append(r[ix['score_2025']])
    G[c]={'s':round(r[ix['mean_score_2025']],2),'sd':round(r[ix['SD_2025']],2),'gr':r[ix['potential25']]}
GR={'Not Exposed':0,'Minimal Exposure':1,'Exposed: Gradient 1':2,'Exposed: Gradient 2':3,'Exposed: Gradient 3':4,'Exposed: Gradient 4':5}
E=json.load(open(esco))
g={};M=[]
for c,v in G.items():
    t=taches[c];g[c]={'fr':E[c]['fr'],'s':v['s'],'sd':v['sd'],'gr':GR[v['gr']],'n':len(t),'h':sum(x>=0.5 for x in t)}
    if c in FN: g[c]['fn']=FN[c]
    noms={E[c]['fr']}|set(E[c]['metiers'])
    for n in sorted(noms): M.append([n,c])
meta={'date':'2026-12-01','sources':{
 'oit':'Gmyrek P., Berg J. et al., 2025, Generative AI and Jobs: A Refined Global Index of Occupational Exposure, ILO Working Paper 140, © OIT, CC BY 4.0, https://doi.org/10.54394/HETP0387 ; scores : https://github.com/pgmyrek/2025_GenAI_scores_ISCO08',
 'esco':'ESCO, Commission européenne (classification européenne des aptitudes, compétences, certifications et professions), libellés français, API https://ec.europa.eu/esco/api, réutilisation libre avec mention de la source',
 'rapprochement':'Rapprochement entre groupes de métiers et les 12 fonctions du site : proposé par Bascule IA, à relire'},
 'avertissement':'Adaptation de travaux de l’OIT (traduction et regroupement). Elle n’a pas été préparée, relue ni approuvée par l’OIT.'}
json.dump({'meta':meta,'g':g,'m':M},open(out,'w'),ensure_ascii=False,separators=(',',':'))
print(len(g),len(M),sum('fn' in x for x in g.values()),set(FN)-set(G))
