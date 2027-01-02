"""Constat de EVT-IND-A1, EVT-VAL-C2 (au 31/12/2026, même fait) et EVT-POU-C3 (au 17/12/2026).
Même méthode que la PR 135 (echanges/entrants/constat-2027-01-02-res/appliquer.py), même clé de couche :
les deux scripts peuvent cohabiter. Référence V13 et estimations historiques conservées.
Depuis la racine : python3 -B echanges/entrants/constat-2027-01-02-val/appliquer.py
"""
import csv, html, io, json, pathlib, re, subprocess, sys
R = pathlib.Path(__file__).resolve().parents[3]
D = R / 'dist'
E = D / 'exports-v13'
KEY = 'rechiffrage_2027_01_02'
I, V, P = 'EVT-IND-A1', 'EVT-VAL-C2', 'EVT-POU-C3'
IDS = (I, V, P)
JO = 'https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000055398620'
CC = 'https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000055400612'
CE = 'https://europa.eu/newsroom/ecpc-failover/pdf/ip-26-2854_fr.pdf'
CE_EN = 'https://europa.eu/newsroom/ecpc-failover/pdf/ip-26-2854_en.pdf'
LAW = 'La loi de finances n° 2026-1330 du 30 décembre 2026, publiée au Journal officiel du 31 décembre, crée à son article 35 un suramortissement pour les équipements robotiques et cobotiques acquis neufs entre le 1er janvier 2027 et le 31 décembre 2029. La décision n° 2026-919 DC du Conseil constitutionnel ne censure pas cet article.'
LAW_EN = 'Finance Act no. 2026-1330 of 30 December 2026, published in the Official Journal on 31 December, creates in Article 35 an accelerated depreciation for robotic and cobotic equipment acquired new between 1 January 2027 and 31 December 2029. Constitutional Council decision no. 2026-919 DC does not strike down this article.'
SAME = ' Même fait que l’événement %s : les deux constats ne valent pas deux réalisations indépendantes.'
SAME_EN = ' Same fact as event %s: the two resolutions do not count as two independent outcomes.'
TT = 'Le 17 décembre 2026, la Commission européenne a adopté contre TikTok une décision de non-conformité au règlement sur les services numériques, avec une amende de 1,91 milliard d’euros (IP/26/2854). Elle vise la conception addictive du service (défilement infini, lecture automatique, flux très personnalisés). Le grief sur la « spirale infernale » des systèmes de recommandation reste au stade préliminaire : le titre « pour ses algorithmes » est plus large que ce qui est jugé.'
TT_EN = 'On 17 December 2026 the European Commission adopted a non-compliance decision under the Digital Services Act against TikTok, with a fine of €1.91 billion (IP/26/2854). It concerns the addictive design of the service (infinite scroll, autoplay, highly personalised feeds). The “rabbit hole” charge about recommender systems is still at the preliminary stage: “for its algorithms” in the title is broader than what has been decided.'
LIM_LAW = 'Établit la promulgation, pas l’usage de la mesure ni ses effets.'
LIM_LAW_EN = 'Establishes enactment, not take-up or effects of the measure.'
LIM_CE = 'Communiqué : texte de la décision non publié ; décision susceptible de recours ; aucun effet mesuré.'
LIM_CE_EN = 'Press release: the decision text is not published; the decision can be appealed; no effect is measured.'
JORF = ('Journal officiel (Légifrance)', 'texte officiel')
# code, libellé FR, libellé EN, url, url EN, date, repère, organisme, nature, limite, limite EN
S_LAW = [('REF-IND-LFI-2026-1330', 'Loi de finances n° 2026-1330 du 30 décembre 2026 (JO du 31), article 35', 'Finance Act no. 2026-1330 of 30 December 2026 (Official Journal of 31 December), Article 35', JO, JO, '2026-12-31', 'article 35', *JORF, LIM_LAW, LIM_LAW_EN),
 ('REF-IND-CC-2026-919', 'Conseil constitutionnel, décision n° 2026-919 DC du 30 décembre 2026 (JO du 31)', 'Constitutional Council, decision no. 2026-919 DC of 30 December 2026 (Official Journal of 31 December)', CC, CC, '2026-12-31', 'dispositif', *JORF, LIM_LAW, LIM_LAW_EN)]
S_CE = [('REF-POU-CE-IP-26-2854', 'Commission européenne, communiqué IP/26/2854 du 17 décembre 2026 (amende infligée à TikTok)', 'European Commission, press release IP/26/2854 of 17 December 2026 (TikTok fine)', CE, CE_EN, '2026-12-17', 'communiqué', 'Commission européenne', 'communiqué officiel', LIM_CE, LIM_CE_EN)]
# date du constat, date affichée, centrale, fourchette, date de l’estimation, FR, EN, sources, thématique
C = {
 I: ('2026-12-31', '31/12/2026', 55, [35, 75], '2026-11-27', LAW + SAME % V, LAW_EN + SAME_EN % V, S_LAW, 'industrie'),
 V: ('2026-12-31', '31/12/2026', 75, [55, 85], '2026-12-04', LAW + ' L’extension à l’IA n’est pas requise par la définition.' + SAME % I, LAW_EN + ' The extension to AI is not required by the definition.' + SAME_EN % I, S_LAW, 'valeur'),
 P: ('2026-12-17', '17/12/2026', 55, [35, 70], '2026-11-27', TT, TT_EN, S_CE, 'pouvoir'),
}
LONG_FR = {'2026-12-31': '31 décembre 2026', '2026-12-17': '17 décembre 2026'}
LONG_EN = {'2026-12-31': '31 December 2026', '2026-12-17': '17 December 2026'}
def read(p): return p.read_bytes().decode('utf-8')
def write(p,s):
 if read(p)!=s: p.write_bytes(s.encode('utf-8'))
def patch(p,old,new):
 s=read(p)
 if new in s:return
 assert old in s,(p,old)
 write(p,s.replace(old,new,1))
def obj(p):
 s=read(p);i=s.index('{');v,n=json.JSONDecoder().raw_decode(s[i:]);return s,i,v,n
def save(p,s,i,v,n):
 compact='":"' in s[i:i+5000]
 write(p,s[:i]+json.dumps(v,ensure_ascii=False,separators=(',',':') if compact else (', ',': '))+s[i+n:])


# Couche des décisions (complète la clé de la PR 135 si elle est déjà là).
p=D/'corrections-finales-data.js';s,i,c,n=obj(p)
before=json.loads(read(D/'explorateur-horizontal-data.json'))['ev']
couche=c.setdefault(KEY,{})
for k,(d,df,pc,rg,de,fr,en,src,th) in C.items():
 if k in couche: continue
 assert before[k]['p']==pc and before[k]['r']==rg,(k,before[k]['p'])
 couche[k]=dict(date=d,centrale=None,fourchette=None,ancienne_centrale=pc,ancienne_fourchette=rg,constat=d,etat='constaté le '+df,raison=fr,sans_choix=True,anciens_choix=before[k]['ch'])
save(p,s,i,c,n)
p=D/'corrections-finales-lecture.js'
patch(p,'const d=f.rechiffrage_2026_12_26?.[id]||','const d=f.'+KEY+'?.[id]||f.rechiffrage_2026_12_26?.[id]||')
patch(p,'function historique(e){const h=historique7',"""function historique(e){const h=historique8(e),n=f."""+KEY+"""?.[e.id];if(!n)return h;if(n.constat)return [{date:n.date,version:'constat',statut_de_la_ligne:n.etat+' : prévision close ('+n.ancienne_centrale+' %, '+n.ancienne_fourchette.join(' à ')+' %)',motif:n.raison},...h.map(x=>/^en vigueur/.test(x.statut_de_la_ligne||'')?{...x,statut_de_la_ligne:'dernière estimation avant le constat'}:x)];return [{date:n.date_archivage,version:'archivage des choix',statut_de_la_ligne:'estimation inchangée (15 %)',motif:n.raison},...h];}
function historique8(e){const h=historique7""")
patch(p,'function constat(id){const n=f.rechiffrage_2026_12_26?.[id];','function constat(id){const n=f.'+KEY+'?.[id]||f.rechiffrage_2026_12_26?.[id];')
# Dans le détail historique, le point de départ est actualisé et les choix ne sont plus actifs.
patch(p,'if(c)r={...r,definition:',"""const nouveau=f."""+KEY+"""?.[e.id];if(nouveau&&p){r={...r,estimation_bascule:{...r.estimation_bascule,frequence_de_base:[r.estimation_bascule.frequence_de_base,nouveau.raison].filter(Boolean).join(' ')},estimations_selon_un_choix:[]};}if(c)r={...r,definition:""")
patch(R/'check-horizontal.cjs','const RC=id=>CF0.rechiffrage_2026_12_26?.[id]?','const RC=id=>CF0.'+KEY+'?.[id]?CF0.'+KEY+'[id]:CF0.rechiffrage_2026_12_26?.[id]?')

for p in (D/'explorateur-horizontal-data.json',D/'explorateur-horizontal-data.js',D/'explorateur-horizontal-data-en.json',R/'variantes/claude-2026-11-29/donnees.json',R/'variantes/claude-2026-11-29/donnees.js'):
 s,i,d,n=obj(p);ev=d['ev'];en=p.name.endswith('-en.json')
 for k,(date,df,pc,rg,de,fr,eng,src,th) in C.items():
  x=ev[k];x['p']=x['r']=None;x['etat']='constaté le '+df
  if 'ch' in x:x['ch']=[]
  if not en:
   x['up']=[fr];x['dn']=[]
   if x.get('inc'):x['inc']=None  # l’incertitude « promulgation » est levée
   for code,lfr,len_,url,url_en,dp,rep,org,nat,lim,lim_en in src:
    if not any(z['c']==code for z in x['src']):
     x['src'].append(dict(c=code,l=lfr,o=org,n=nat,lim=lim,u=url,ur=0))
 save(p,s,i,d,n)

def replace(s,pattern,fn):
 s,n=re.subn(pattern,fn,s,count=1,flags=re.S);assert n==1,pattern;return s
def append_sources(s,en,src):
 if src[0][4 if en else 3] in s:return s
 bloc=''.join('<div class="tracking"><p><a href="'+x[4 if en else 3]+'">'+html.escape(x[2 if en else 1])+'</a></p><p class="fnote">'+html.escape(x[10 if en else 9])+'</p></div>' for x in src)
 def f(m):
  total=int(m[2])+len(src);t=m[3]
  t=t.replace(' source,',' sources,').replace('with its nature','with their nature')
  return m[1]+str(total)+t+bloc
 return replace(s,r'(<h2>Sources</h2><p class="fnote">)(\d+)([^<]*</p><div>)',f)
for en in (False,True):
 base=D/('en/evenements' if en else 'evenements')
 for k,(date,df,pc,rg,de,fr,eng,src,th) in C.items():
  p=base/(k.lower()+'.html');s=read(p)
  if src[0][4 if en else 3] in s:continue
  txt=eng if en else fr
  etat='resolved on '+df+' · '+txt if en else 'constaté au '+df+' · '+txt
  s=replace(s,r'(<dt>(?:État|Status)</dt><dd>).*?(</dd>)',lambda m:m[1]+html.escape(etat)+m[2])
  dj='/'.join(reversed(de.split('-')))
  hist=('Resolved on '+df+': forecast closed. The '+str(int(de[8:]))+(' November' if de[5:7]=='11' else ' December')+' 2026 estimate is retained in history: <b>'+str(pc)+'%</b> ('+str(rg[0])+'% to '+str(rg[1])+'%).') if en else ('Constaté le '+df+' : prévision close. Estimation du '+dj+' conservée à l’historique : <b>'+str(pc)+' %</b> ('+str(rg[0])+' % à '+str(rg[1])+' %).')
  s=replace(s,r'(<p class="likelihood">).*?(</p>)',lambda m:m[1]+hist+m[2])
  old='Observatory estimate: %d%%, not calibrated.'%pc if en else 'Estimation de l’observatoire : %d %%, non calibrée.'%pc
  assert old in s,(p,old)
  s=s.replace(old,'Resolved on '+LONG_EN[date]+'.' if en else 'Constaté le '+LONG_FR[date]+'.')
  s=replace(s,r'(<h3>(?:Starting point|Point de départ)</h3><p>).*?(</p>)',lambda m:m[1]+html.escape(txt)+m[2])
  s=replace(s,r'<h3>(?:Signals to watch|Signaux à surveiller)</h3><ul>.*?</ul>',lambda m:'<h3>'+('Resolution evidence' if en else 'Preuve de constat')+'</h3><p>'+html.escape(txt)+'</p>')
  s=s.replace('<h3>Why this figure</h3>' if en else '<h3>Pourquoi ce chiffre</h3>','<h3>Arguments for the original estimate (historical)</h3>' if en else '<h3>Arguments de l’estimation initiale (historique)</h3>')
  s=s.replace('<h3>What weighs against</h3>' if en else '<h3>Ce qui va contre</h3>','<h3>Counterarguments (historical)</h3>' if en else '<h3>Arguments contraires (historique)</h3>')
  s=append_sources(s,en,src);write(p,s)
 p=base/'index.html';s=read(p)
 for k in IDS:
  if not re.search(r'/'+k.lower()+r'">[^<]*</a> · (?:constaté|resolved)',s):
   s=replace(s,r'(/'+k.lower()+r'">[^<]*</a> · )[^<]*',lambda m:m[1]+('resolved' if en else 'constaté'))
 write(p,s)

def csv_edit(p,modify=lambda d:d,addition=()):
 s=read(p);eol='\r\n' if '\r\n' in s else '\n';parts=s.splitlines(keepends=True)
 r=csv.reader(parts,delimiter=';');fields=[x.lstrip('\ufeff') for x in next(r)]
 out=parts[:r.line_num];pos=r.line_num
 def encode(row):
  b=io.StringIO(newline='');csv.writer(b,delimiter=';',lineterminator=eol).writerow(row);return b.getvalue()
 existing=[]
 for row in r:
  raw=''.join(parts[pos:r.line_num]);pos=r.line_num;d=dict(zip(fields,row));existing.append(d)
  z=modify(dict(d));out.append(raw if z==d else encode([z.get(f,'') for f in fields]))
 for z in addition:
  if not any(all(d.get(k)==v for k,v in z.items()) for d in existing):out.append(encode([z.get(f,'') for f in fields]))
 write(p,''.join(out))
def historical(d):
 k=d['evenement']
 if k in C and d['statut_de_la_ligne'].startswith('en vigueur'):
  date,df,pc,rg,de,fr,eng,src,th=C[k]
  assert int(d['centrale_pct'])==pc
  d['statut_de_la_ligne']='réalisé le '+df+' (constaté)'
  d['compte_dans_une_mesure_de_reussite']='oui : réalisé avant l’échéance'+{I:' ; même fait que '+V+', à ne compter qu’une fois',V:' ; même fait que '+I+', à ne compter qu’une fois',P:''}[k]
  d['correction']+=(' | ' if d['correction'] else '')+'Constat : '+{I:'loi n° 2026-1330 publiée au JO du 31/12/2026, art. 35. '+JO,V:'loi n° 2026-1330 publiée au JO du 31/12/2026, art. 35. '+JO,P:'IP/26/2854 du 17/12/2026. '+CE}[k]
 return d
csv_edit(E/'estimations_historique.csv',historical)
refs=[];links=[];vus=set()
for k,(date,df,pc,rg,de,fr,eng,src,th) in C.items():
 for code,lfr,len_,url,url_en,dp,rep,org,nat,lim,lim_en in src:
  if code not in vus:
   vus.add(code)
   refs.append(dict(code=code,indicateur=lfr,date_ou_periode=dp,territoire='Union européenne' if k==P else 'France',population_et_champ='Utilisateurs européens' if k==P else 'Entreprises industrielles',definition_et_denominateur='Décision de non-conformité avec amende' if k==P else 'Promulgation du suramortissement des équipements robotiques',source=lfr,organisme=org,date_publication=dp,url=url,repere_dans_le_fichier=rep,nature=nat,limite=lim,controle_session_principale='source primaire lue',thematique=th,lot='constat-2027-01-02-val'))
  links.append(dict(evenement=k,type='source primaire',code=code,libelle=lfr,organisme_ou_source=org,nature=nat,limite=lim,url=url))
csv_edit(E/'sources_references.csv',addition=refs)
csv_edit(E/'evenement_sources.csv',addition=links)

# Accueil (nuage et compteurs) et contrôles : compteurs seulement, 3 actifs de moins, 3 constatés de plus.
subprocess.run([sys.executable,'-B',str(R/'echanges/outils/accueil_vivant.py')],check=True,cwd=R)
p=R/'check-v13.cjs';s=read(p)
if "constat('EVT-POU-C3')" not in s:
 for motif in (r"(value:'active'\}\}\);assert\.equal\(a\.visibleItems\(\)\.length,)(2\d\d)",r"(value:'resolved'\}\}\);assert\.equal\(a\.visibleItems\(\)\.length,)(\d+)"):
  s=replace(s,motif,lambda m:m[1]+str(int(m[2])+(-3 if 'active' in m[1] else 3)))
 if not s.endswith('\n'):s+='\n'
 s+="{const c=ctx.window.BasculeCorrections;for(const [id,d,p] of [['EVT-IND-A1','2026-12-31',55],['EVT-VAL-C2','2026-12-31',75],['EVT-POU-C3','2026-12-17',55]]){assert.equal(c.constat(id).constat,d);assert.equal(c.rechiffre(id).ancienne_centrale,p);}}\n"
 write(p,s)
print('IND-A1 et VAL-C2 : constat 31/12/2026 (même fait). POU-C3 : constat 17/12/2026.')
