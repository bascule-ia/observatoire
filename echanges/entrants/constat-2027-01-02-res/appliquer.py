"""Constat RES-B2 au 10/12/2026 et archivage des choix RES-A3.
Décision du 02/01/2027. Référence V13 et estimations historiques conservées.
Depuis la racine : python3 -B echanges/entrants/constat-2027-01-02-res/appliquer.py
"""
import csv, html, io, json, pathlib, re
R = pathlib.Path(__file__).resolve().parents[3]
D = R / 'dist'
E = D / 'exports-v13'
B, A = 'EVT-RES-B2', 'EVT-RES-A3'
KEY = 'rechiffrage_2027_01_02'
URL = 'https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000055222394'
ORDER = 'https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000055279622'
FR = 'Le décret n° 2026-1142 est paru au Journal officiel du 10 décembre 2026. Il fixe les seuils d’efficacité électrique et d’usage de l’eau de refroidissement conditionnant le tarif réduit d’accise, pour les consommations dont l’accise devient exigible à compter du 1er janvier 2027.'
EN = 'Decree no. 2026-1142 was published in the Official Journal on 10 December 2026. It sets electricity efficiency and cooling-water-use thresholds for the reduced excise rate, for consumption on which excise becomes due from 1 January 2027.'
AFR = 'Le décret est publié ; il ne préjuge pas des volumes que mesurera l’Arcep en 2029 sur un panel comparable. L’estimation de 15 % du 4 décembre reste inchangée ; les anciens cas conditionnels (20 % et 35 %) sont archivés, pas réutilisés comme nouvelle estimation.'
AEN = 'The decree has been published; it does not determine the volumes Arcep will measure in 2029 on a comparable panel. The 15% estimate of 4 December is unchanged; the former conditional cases (20% and 35%) are archived, not reused as a new estimate.'
LIMIT = 'Conditions d’accès au tarif réduit, pas un plafond national de prélèvements ni une mesure des effets.'
LIMIT_EN = 'Eligibility criteria for the reduced rate, not a national withdrawal cap or a measurement of effects.'
SRC = [
 ('REF-RES-ACCISE-DECRET-2026-1142','Décret n° 2026-1142 du 9 décembre 2026 (JO du 10 décembre)','Decree no. 2026-1142 of 9 December 2026 (Official Journal of 10 December)',URL,'2026-12-10','articles 4, 6 et 7'),
 ('REF-RES-ACCISE-ARRETE-2026-12-14','Arrêté du 14 décembre 2026 (JO du 18 décembre), modalités de mesure','Order of 14 December 2026 (Official Journal of 18 December), measurement methods',ORDER,'2026-12-18','article 1')
]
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

# Couche des décisions : aucun changement de probabilité de RES-A3.
p=D/'corrections-finales-data.js';s,i,c,n=obj(p)
before=json.loads(read(D/'explorateur-horizontal-data.json'))['ev']
if KEY not in c:
 assert before[B]['p']==55 and before[A]['p']==15
 c[KEY]={
  B:dict(date='2026-12-10',centrale=None,fourchette=None,ancienne_centrale=55,ancienne_fourchette=[35,70],constat='2026-12-10',etat='constaté le 10/12/2026',raison=FR,sans_choix=True,anciens_choix=before[B]['ch']),
  A:dict(date='2026-12-04',centrale=15,fourchette=[5,30],ancienne_centrale=15,ancienne_fourchette=[5,30],sans_choix=True,anciens_choix=before[A]['ch'],date_archivage='2027-01-02',raison=AFR)
 }
 save(p,s,i,c,n)
p=D/'corrections-finales-lecture.js'
patch(p,'const d=f.rechiffrage_2026_12_26?.[id]||','const d=f.'+KEY+'?.[id]||f.rechiffrage_2026_12_26?.[id]||')
patch(p,'function historique(e){const h=historique7',"""function historique(e){const h=historique8(e),n=f."""+KEY+"""?.[e.id];if(!n)return h;if(n.constat)return [{date:n.date,version:'constat',statut_de_la_ligne:n.etat+' : prévision close ('+n.ancienne_centrale+' %, '+n.ancienne_fourchette.join(' à ')+' %)',motif:n.raison},...h.map(x=>/^en vigueur/.test(x.statut_de_la_ligne||'')?{...x,statut_de_la_ligne:'dernière estimation avant le constat'}:x)];return [{date:n.date_archivage,version:'archivage des choix',statut_de_la_ligne:'estimation inchangée (15 %)',motif:n.raison},...h];}
function historique8(e){const h=historique7""")
patch(p,'function constat(id){const n=f.rechiffrage_2026_12_26?.[id];','function constat(id){const n=f.'+KEY+'?.[id]||f.rechiffrage_2026_12_26?.[id];')
# Dans le détail historique, le point de départ est actualisé et les choix ne sont plus actifs.
patch(p,'if(c)r={...r,definition:',"""const nouveau=f."""+KEY+"""?.[e.id];if(nouveau&&p){r={...r,estimation_bascule:{...r.estimation_bascule,frequence_de_base:[r.estimation_bascule.frequence_de_base,nouveau.raison].filter(Boolean).join(' ')},estimations_selon_un_choix:[]};}if(c)r={...r,definition:""")
patch(R/'check-horizontal.cjs','const RC=id=>CF0.rechiffrage_2026_12_26?.[id]?','const RC=id=>CF0.'+KEY+'?.[id]?CF0.'+KEY+'[id]:CF0.rechiffrage_2026_12_26?.[id]?')
# Les couches affichées et variantes existantes ne sont pas recalculées globalement.
for p in (D/'explorateur-horizontal-data.json',D/'explorateur-horizontal-data.js',D/'explorateur-horizontal-data-en.json',R/'variantes/claude-2026-11-29/donnees.json',R/'variantes/claude-2026-11-29/donnees.js'):
 s,i,d,n=obj(p);ev=d['ev'];en=p.name.endswith('-en.json')
 x=ev[B];x['p']=x['r']=None;x['etat']='constaté le 10/12/2026'
 for k in (A,B):
  x=ev[k]
  if 'ch' in x:x['ch']=[]
  if not en:
   if k==B:
    x['up']=[FR];x['dn']=[]
   else:
    if AFR not in x['pour']:x['pour']=[AFR]+x['pour']
   for code,fr,eng,url,date,article in SRC:
    if not any(z['c']==code for z in x['src']):
     x['src'].append(dict(c=code,l=fr,o='Journal officiel (Légifrance)',n='texte officiel',lim=LIMIT,u=url,ur=0))
 save(p,s,i,d,n)

def replace(s,pattern,fn):
 s,n=re.subn(pattern,fn,s,count=1,flags=re.S);assert n==1,pattern;return s
def append_sources(s,en):
 if URL in s:return s
 h='Sources';x='sources, with their nature and limitations.' if en else 'sources, avec leur nature et leurs limites.'
 s=replace(s,r'(<h2>Sources</h2><p class="fnote">)(\d+)([^<]*</p><div>)',lambda m:m[1]+str(int(m[2])+len(SRC))+m[3]+''.join('<div class="tracking"><p><a href="'+u+'">'+html.escape(eng if en else fr)+'</a></p><p class="fnote">'+html.escape(LIMIT_EN if en else LIMIT)+'</p></div>' for _,fr,eng,u,_,_ in SRC))
 return s
for en in (False,True):
 base=D/('en/evenements' if en else 'evenements')
 for k in (A,B):
  p=base/(k.lower()+'.html');s=read(p)
  if URL in s:continue
  # Les anciennes variantes restent dans la référence / correction et sont décrites comme historiques.
  s=replace(s,r'<h3>(?:Selon les choix faits|Depending on the choices made)</h3><ul>.*?</ul><p class="fnote">.*?</p>',lambda m:'')
  if k==B:
   etat='resolved on 10/12/2026 · '+EN if en else 'constaté au 10/12/2026 · '+FR
   s=replace(s,r'(<dt>(?:État|Status)</dt><dd>).*?(</dd>)',lambda m:m[1]+html.escape(etat)+m[2])
   hist='Resolved on 10/12/2026: forecast closed. The 4 December 2026 estimate is retained in history: <b>55%</b> (35% to 70%).' if en else 'Constaté le 10/12/2026 : prévision close. Estimation du 04/12/2026 conservée à l’historique : <b>55 %</b> (35 % à 70 %).'
   s=replace(s,r'(<p class="likelihood">).*?(</p>)',lambda m:m[1]+hist+m[2])
   s=s.replace('Observatory estimate: 55%, not calibrated.' if en else 'Estimation de l’observatoire : 55 %, non calibrée.','Resolved on 10 December 2026.' if en else 'Constaté le 10 décembre 2026.')
   s=replace(s,r'(<h3>(?:Starting point|Point de départ)</h3><p>).*?(</p>)',lambda m:m[1]+html.escape(EN if en else FR)+m[2])
   s=replace(s,r'<h3>(?:Signals to watch|Signaux à surveiller)</h3><ul>.*?</ul>',lambda m:'<h3>'+('Resolution evidence' if en else 'Preuve de constat')+'</h3><p>'+html.escape(EN if en else FR)+'</p>')
   # Arguments datés, pas des signaux encore actifs.
   s=s.replace('<h3>Why this figure</h3>' if en else '<h3>Pourquoi ce chiffre</h3>','<h3>Arguments for the original estimate (historical)</h3>' if en else '<h3>Arguments de l’estimation initiale (historique)</h3>')
   s=s.replace('<h3>What weighs against</h3>' if en else '<h3>Ce qui va contre</h3>','<h3>Counterarguments (historical)</h3>' if en else '<h3>Arguments contraires (historique)</h3>')
  else:
   s=replace(s,r'(<h3>(?:Starting point|Point de départ)</h3><p>).*?(</p>)',lambda m:m[0]+'<p>'+html.escape(AEN if en else AFR)+'</p>')
  s=append_sources(s,en);write(p,s)
 p=base/'index.html';s=read(p)
 if not re.search(r'/evt-res-b2">[^<]*</a> · (?:constaté|resolved)',s):
  s=replace(s,r'(/evt-res-b2">[^<]*</a> · )[^<]*',lambda m:m[1]+('resolved' if en else 'constaté'))
  write(p,s)

# Historique téléchargeable, sans réécrire les lignes de référence.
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
 if d['evenement']==B and d['rang']=='2':
  d['statut_de_la_ligne']='réalisé le 10/12/2026 (constaté)';d['compte_dans_une_mesure_de_reussite']='oui : réalisé avant l’échéance'
  if URL not in d['correction']:d['correction']+=' | Constat : décret n° 2026-1142 publié au JO du 10/12/2026. '+URL
 return d
csv_edit(E/'estimations_historique.csv',historical)
refs=[];links=[]
for code,fr,eng,url,date,article in SRC:
 refs.append(dict(code=code,indicateur=fr,date_ou_periode=date,territoire='France',population_et_champ='Centres de données',definition_et_denominateur='Critères d’accès au tarif réduit d’accise sur l’électricité',source=fr,organisme='Journal officiel (Légifrance)',date_publication=date,url=url,repere_dans_le_fichier=article,nature='texte officiel',limite=LIMIT,controle_session_principale='source primaire lue',thematique='ressources',lot='constat-2027-01-02-res'))
 for k in (A,B):links.append(dict(evenement=k,type='source primaire',code=code,libelle=fr,organisme_ou_source='Journal officiel (Légifrance)',nature='texte officiel',limite=LIMIT,url=url))
csv_edit(E/'sources_references.csv',addition=refs)
csv_edit(E/'evenement_sources.csv',addition=links)
print('RES-B2 : constat 10/12/2026. RES-A3 : 15 %, choix archivés.')
