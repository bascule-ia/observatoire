import json,sys,openpyxl,collections
ilo,esco,out=sys.argv[1:4]  # argv[4] : dist/data/scenarios.json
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
GENERAL=['SC-117','SC-129','SC-134']
# Enjeu (famille de conséquences du site) par lequel poursuivre la ligne pour un métier non relié aux 12 fonctions.
CQM={'22':'CQ-SANTE','32':'CQ-SANTE','53':'CQ-SANTE','23':'CQ-EDUCATION','21':'CQ-SCIENCES','264':'CQ-POUVOIR','54':'CQ-POUVOIR',
 '6':'CQ-INDUSTRIE','7':'CQ-INDUSTRIE','8':'CQ-INDUSTRIE','93':'CQ-INDUSTRIE','52':'CQ-SERVICES','51':'CQ-SERVICES','42':'CQ-SERVICES'}
def cqm(c):
    for n in (3,2,1):
        if c[:n] in CQM: return CQM[c[:n]]
    return None
def scm(c):
    for n in (3,2,1):
        if c[:n] in SCM: return SCM[c[:n]]
    return []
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
    if scm(c): g[c]['sc']=scm(c)
    if cqm(c): g[c]['cq']=cqm(c)
    noms={E[c]['fr']}|set(E[c]['metiers'])
    for n in sorted(noms): M.append([n,c])
meta={'date':'2026-12-01','sources':{
 'oit':'Gmyrek P., Berg J. et al., 2025, Generative AI and Jobs: A Refined Global Index of Occupational Exposure, ILO Working Paper 140, © OIT, CC BY 4.0, https://doi.org/10.54394/HETP0387 ; scores : https://github.com/pgmyrek/2025_GenAI_scores_ISCO08',
 'esco':'ESCO, Commission européenne (classification européenne des aptitudes, compétences, certifications et professions), libellés français, API https://ec.europa.eu/esco/api, réutilisation libre avec mention de la source',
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
