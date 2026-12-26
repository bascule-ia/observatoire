#!/usr/bin/env python3
"""Accueil « vivant » de Bascule IA (13/12/2026, mis en ligne avec l'accord de Clément).
Insère dans dist/index.html et dist/en.html, entre les marqueurs BASCULE VIVANT, le nuage des
événements (un point par événement, rangé par probabilité), « Ce qui a bougé », les échéances et
le bandeau d'enquête. Le bloc inséré ne contient aucun texte : tous les libellés viennent de la
table L de dist/accueil-vivant-data.js (français) ou dist/accueil-vivant-data-en.js (anglais),
choisie selon la langue de la page. Aucun chiffre nouveau : tout vient des données publiées.
Usage : python3 -B echanges/outils/accueil_vivant.py   (depuis la racine du dépôt ; rejouable)"""
import json, csv, re, collections, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
DIST = R / 'dist'
d = json.loads((DIST / 'explorateur-horizontal-data.json').read_text(encoding='utf-8'))

den = json.loads((DIST / 'explorateur-horizontal-data-en.json').read_text(encoding='utf-8'))
COURT_EN = {'CQ-REVENUS': 'Incomes', 'CQ-ORGANISATIONS': 'Companies', 'CQ-EMPLOI': 'Jobs', 'CQ-EDUCATION': 'Education',
            'CQ-RESSOURCES': 'Energy', 'CQ-POUVOIR': 'Power', 'CQ-CONTROLE': 'Control of AI', 'CQ-SERVICES': 'Services',
            'CQ-INDUSTRIE': 'Industry', 'CQ-POPULATION': 'Territories', 'CQ-SCIENCES': 'Science', 'CQ-FINANCE': 'Finance',
            'CQ-SANTE': 'Health', 'CQ-STABILITE': 'Stability', 'CQ-LIENS': 'Social ties'}
COURT = {'CQ-REVENUS': 'Revenus', 'CQ-ORGANISATIONS': 'Entreprises', 'CQ-EMPLOI': 'Emploi', 'CQ-EDUCATION': 'Éducation',
         'CQ-RESSOURCES': 'Énergie', 'CQ-POUVOIR': 'Pouvoir', 'CQ-CONTROLE': 'Contrôle de l’IA', 'CQ-SERVICES': 'Services',
         'CQ-INDUSTRIE': 'Industrie', 'CQ-POPULATION': 'Territoires', 'CQ-SCIENCES': 'Sciences', 'CQ-FINANCE': 'Finance',
         'CQ-SANTE': 'Santé', 'CQ-STABILITE': 'Stabilité', 'CQ-LIENS': 'Liens sociaux'}
fam = [{'id': c['id'], 't': c['t'], 'c': COURT[c['id']], 'n': len(c['ev'])} for c in d['cq']]
famde = collections.defaultdict(list)
for i, c in enumerate(d['cq']):
    for e in c['ev']:
        famde[e].append(i)

ev = []
for k, e in d['ev'].items():
    issue = ''
    if e.get('is'):
        m = max(e['is'], key=lambda x: x['p'])
        p, issue = m['p'], m['s']
    elif e.get('p') is not None:
        p = e['p']
    else:
        continue
    an = re.findall(r'20\d\d', e.get('ech', ''))
    ev.append({'id': k, 't': e['t'], 'd': e.get('d', ''), 'p': p, 'i': issue, 'e': e.get('ech', ''),
               'a': int(an[-1]) if an else None, 'f': famde.get(k, []), 'c': e.get('cf', ''),
               'o': 1 if e.get('etat', '').startswith('constaté') else 0})
ev.sort(key=lambda x: (x['p'], x['id']))

# Probabilités réestimées : historique publié (4/12) et réexamen du 5/12 (AGENTS.md § 4).
hist = collections.defaultdict(list)
for r in csv.DictReader((DIST / 'exports-v13/estimations_historique.csv').open(encoding='utf-8'), delimiter=';'):
    hist[r['evenement']].append(r)
mv = []
for k, l in hist.items():
    l4 = [r for r in l if r['date'] == '2026-12-04']
    l0 = [r for r in l if r['date'] < '2026-12-04']
    if l4 and l0 and k in d['ev']:
        mv.append({'id': k, 't': d['ev'][k]['t'], 'de': int(l0[-1]['centrale_pct']), 'a': int(l4[-1]['centrale_pct']), 'j': '2026-12-04'})
for k, de, a in [('EVT-EMP-A6', 75, 70), ('EVT-EMP-B3', 45, 35), ('EVT-EMP-T2', 30, 25), ('EVT-EMP-C1', 65, 60)]:
    mv.append({'id': k, 't': d['ev'][k]['t'], 'de': de, 'a': a, 'j': '2026-12-05'})
for k, de, a in [('EVT-POP-A1', 40, 95), ('EVT-ORG-A1', 60, 90), ('EVT-EMP-T1', 60, 92), ('EVT-POU-A1', 55, 92), ('EVT-ORG-A2', 35, 45), ('EVT-RES-T1', 70, 80), ('EVT-RES-T2', 75, 85)]:
    mv.append({'id': k, 't': d['ev'][k]['t'], 'de': de, 'a': a, 'j': '2026-12-23'})
mv.append({'id': 'EVT-VAL-A3', 't': d['ev']['EVT-VAL-A3']['t'], 'de': 30, 'a': 80, 'j': '2026-12-25'})
mv.append({'id': 'EVP-PAS1-E1', 't': d['ev']['EVP-PAS1-E1']['t'], 'de': 35, 'a': 4, 'j': '2026-12-26'})
mv.append({'id': 'EVP-PPO3-A1', 't': d['ev']['EVP-PPO3-A1']['t'], 'de': 45, 'a': 80, 'j': '2026-12-26'})
mv.append({'id': 'EVP-PAS2-E1', 't': d['ev']['EVP-PAS2-E1']['t'], 'de': 30, 'a': 20, 'j': '2026-12-26'})
mv.append({'id': 'EVT-POP-B2', 't': d['ev']['EVT-POP-B2']['t'], 'de': 65, 'a': 40, 'j': '2026-12-26'})
mv.append({'id': 'EVT-AUT-C3', 't': d['ev']['EVT-AUT-C3']['t'], 'de': 10, 'a': 4, 'j': '2026-12-26'})
mv.append({'id': 'EVP-PPO3-E1', 't': d['ev']['EVP-PPO3-E1']['t'], 'de': 35, 'a': 10, 'j': '2026-12-26'})
mv.append({'id': 'EVP-PA1-A1', 't': d['ev']['EVP-PA1-A1']['t'], 'de': 65, 'a': 90, 'j': '2026-12-26'})
mv.append({'id': 'EVP-PI2-D1', 't': d['ev']['EVP-PI2-D1']['t'], 'de': 40, 'a': 45, 'j': '2026-12-26'})
mv.append({'id': 'EVT-AUT-C2', 't': d['ev']['EVT-AUT-C2']['t'], 'de': 70, 'a': 85, 'j': '2026-12-26'})
cur = {x['id']: x['p'] for x in ev}
for m in mv:  # garde-fou : l'arrivée doit être la valeur affichée aujourd'hui, sauf réestimation ultérieure
    m['ok'] = cur.get(m['id']) == m['a']
mv = [m for m in mv if m['ok']]
for m in mv: del m['ok']
mv.sort(key=lambda m: (-abs(m['a'] - m['de']), m['id']))

# Entrées récentes dans l'observatoire (journal Git du dépôt public, pages déjà en ligne).
nv = [
 {'j': '2026-12-24', 't': 'Voitures sans conducteur : 68 % d’accidents en moins que les humains, selon un institut indépendant', 'u': '/scenarios/sc-047', 'k': 'Mesure'},
 {'j': '2026-12-24', 't': 'Robots humanoïdes : près de quatre fois plus de livraisons en un an', 'u': '/scenarios/sc-041', 'k': 'Mesure'},
 {'j': '2026-12-24', 't': 'La Chine autorise la vente d’un implant cerveau-machine', 'u': '/scenarios/sc-038', 'k': 'Signaux'},
 {'j': '2026-12-23', 't': 'Trouver des failles va plus vite que les réparer', 'u': '/sujets/correction-des-failles', 'k': 'Hypothèse'},
 {'j': '2026-12-23', 't': 'Les jeunes quittent les métiers exposés avant les pertes d’emploi', 'u': '/sujets/jeunes-metiers-exposes', 'k': 'Hypothèse'},
 {'j': '2026-12-23', 't': 'Responsables sans comprendre', 'u': '/sujets/responsables-sans-comprendre', 'k': 'Hypothèse'},
 {'j': '2026-12-23', 't': 'L’électricité accordée sous condition', 'u': '/sujets/electricite-sous-condition', 'k': 'Hypothèse'},
 {'j': '2026-12-23', 't': 'Entreprises : une sur trois utilise l’IA dans l’Union européenne, contre une sur cinq un an plus tôt', 'u': '/scenarios/sc-013', 'k': 'Mesure'},
 {'j': '2026-12-23', 't': 'Failles logicielles : l’IA en trouve à grande échelle, la correction ne suit qu’en partie', 'u': '/scenarios/sc-094', 'k': 'Mesure'},
 {'j': '2026-12-23', 't': 'Singapour : plus d’entreprises utilisatrices d’IA déclarent réduire leurs effectifs', 'u': '/scenarios/sc-134', 'k': 'Mesure'},
 {'j': '2026-12-21', 't': 'En Suisse, l’IA générative aurait ajouté 0,8 point de chômage', 'u': '/scenarios/sc-129', 'k': 'Mesure'},
 {'j': '2026-12-21', 't': 'Explosion récursive : première estimation de l’observatoire', 'u': '/scenarios/sc-005', 'k': 'Estimation'},
 {'j': '2026-12-21', 't': 'Au travail, deux utilisateurs d’IA sur trois passent par des outils non fournis', 'u': '/scenarios/sc-137', 'k': 'Mesure'},
 {'j': '2026-12-20', 't': 'Chez Anthropic, 43 000 agents en octobre ; l’IA mène environ la moitié de la recherche (51 % fin novembre)', 'u': '/scenarios/sc-008', 'k': 'Mesure'},
 {'j': '2026-12-17', 't': 'Les dirigeants, prochains exposés ?', 'u': '/sujets/dirigeants-exposes', 'k': 'Hypothèse'},
 {'j': '2026-12-15', 't': 'IGF de Nairobi : agents, sécurité et gouvernance mondiale', 'u': '/scenarios/sc-126', 'k': 'Signaux'},
 {'j': '2026-12-14', 't': 'Chine : à peine 37 % du calcul d’IA réellement utilisé', 'u': '/scenarios/sc-140', 'k': 'Mesure'},
 {'j': '2026-12-12', 't': 'Les modèles jugent-ils une piste de recherche mieux que des experts ?', 'u': '/scenarios/sc-001', 'k': 'Mesure'},
 {'j': '2026-12-12', 't': '29 nouveaux futurs : frontières technologiques', 'u': '/sujets/frontieres-technologiques', 'k': 'Scénarios'},
 {'j': '2026-12-12', 't': 'La fin de l’opacité humaine ?', 'u': '/sujets/opacite-humaine', 'k': 'Dossier'},
]
for n in nv:
    assert (DIST / (n['u'].lstrip('/') + '.html')).exists(), n['u']
for x in ev:
    assert (DIST / 'evenements' / (x['id'].lower() + '.html')).exists(), x['id']

# Événements rattachés à chaque fonction (mêmes liens que l'exploration pas à pas : repères et chemins des tâches).
ids = {x['id'] for x in ev}
fn = {}
for f in d['fn']:
    s = set()
    for pr in f['pr']:
        s |= {r['e'] for r in pr['rep']}
        for ch in pr['ch']:
            s |= set(d['chem'][ch]['ev'])
    fn[f['id']] = {'t': f['t'], 'ev': sorted(s & ids)}

L_FR = r"""{intro:'__N__ événements datés, un point chacun. Plus un point est à droite, plus il a de chances d’arriver.',
cherche:'Votre métier : infirmier, comptable, enseignant…',chercheA:'Chercher votre métier ou un sujet',filtrer:'Filtrer par enjeu',
plus:'Tous les enjeux +',moins:'Moins d’enjeux −',peu:'← peu probable',tres:'très probable →',cfm:'confiance moyenne',cff:'confiance faible',
carnet:'Votre carnet',bouge:'Ce qui a bougé',reev:'Les chances réévaluées',entre:'Entré dans l’observatoire',saura:'Ce qu’on saura, et quand',paris:'Les paris les plus ouverts, année par année',
enqk:'Enquête · 4 chapitres',enqt:'Où sont passés les débutants ?',enqp:'Ce qu’on mesure, ce qui va contre, ce qui peut arriver et qui peut agir.',enqgo:'Lire l’enquête →',
enq1:'Métiers les plus exposés',enqv1:'−28 %',enq2:'Moins exposés',enqv2:'−8 %',enq3:'Embauches en CDI des 21-29 ans depuis fin 2022',enqu:'/enquetes/premier-emploi',
pc:' %',moins5:'moins de 5 %',dp:' : ',un2:'1 chance sur 2',mois:['janv.','févr.','mars','avr.','mai','juin','juil.','août','sept.','oct.','nov.','déc.'],
mots:p=>{if(p>=95)return 'quasi certain';if(p<=5)return 'très peu probable';const n=Math.round(p/10);return n<=1?'environ 1 chance sur 10':'environ '+n+' chances sur 10'},
evu:'/evenements/',metu:'/data/metiers.json',tout:'Tout chiffré',dujour:'Événement du jour',constate:'déjà constaté, poursuite estimée',estim:'estimation',
issue:'Issue la plus probable : ',onsaura:'On saura :',conf:'Confiance :',sources:'Sources et limites →',garde:'★ Gardé',garder:'☆ Garder',hasard:'Un autre au hasard',
explorer:t=>'Explorer « '+t+' » pas à pas',pro:'Estimation de Claude, modèle d’IA, non calibrée.',virg:n=>String(n).replace('.',','),
niv:['non exposé','exposition minimale','exposé, niveau 1 sur 4','exposé, niveau 2 sur 4','exposé, niveau 3 sur 4','exposé, niveau 4 sur 4'],
metiers:'Métiers',evs:'Événements',groupe:'Groupe de métiers',autre:'Autre nom de : ',rappr:'Rapproché de : ',rien:'Rien trouvé. Essayez un autre mot.',
votre:'Votre métier',allumes:(n,v)=>'<b>'+n+' événements</b> restent allumés dans le nuage : ceux de « '+v+' ».',sur1:'sur 1',
oit:'Part des tâches que l’IA générative pourrait faire (OIT, 2025). Exposé ne veut pas dire remplacé.',taches:'Mes tâches pas à pas',pas:'Explorer pas à pas',changer:'Fermer',
nouveau:'Nouveau',depuis:(n,j)=>n?n+' nouveauté'+(n>1?'s':'')+' depuis votre visite du '+j:'Rien de neuf depuis votre visite du '+j,depuis0:n=>n+' chances réévaluées depuis le 4 décembre',
averif:n=>n+' événement'+(n>1?'s':'')+' à vérifier'}"""
L_EN = r"""{intro:'__N__ dated events, one dot each. The further right a dot is, the more likely the event.',
cherche:'Your job: nurse, accountant, teacher…',chercheA:'Search for your job or a topic',filtrer:'Filter by issue',
plus:'All issues +',moins:'Fewer issues −',peu:'← unlikely',tres:'very likely →',cfm:'medium confidence',cff:'low confidence',
carnet:'Your notebook',bouge:'What has moved',reev:'Re-estimated chances',entre:'New in the observatory',saura:'What we will know, and when',paris:'The most open bets, year by year',
enqk:'Investigation · 4 chapters',enqt:'Where did the beginners go?',enqp:'What is measured, what goes against it, what may happen and who can act.',enqgo:'Read the investigation →',
enq1:'Most exposed occupations',enqv1:'−28%',enq2:'Least exposed',enqv2:'−8%',enq3:'Permanent hires of 21-29 year-olds since late 2022 (France)',enqu:'/en/enquetes/premier-emploi',
pc:'%',moins5:'less than 5%',dp:': ',un2:'1 chance in 2',mois:['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
mots:p=>{if(p>=95)return 'almost certain';if(p<=5)return 'very unlikely';const n=Math.round(p/10);return n<=1?'about 1 chance in 10':'about '+n+' chances in 10'},
evu:'/en/evenements/',metu:'/data/metiers-en.json',tout:'All estimated',dujour:'Event of the day',constate:'already observed, continuation estimated',estim:'estimate',
issue:'Most likely outcome: ',onsaura:'We will know:',conf:'Confidence:',sources:'Sources and limits →',garde:'★ Saved',garder:'☆ Save',hasard:'Another one at random',
explorer:t=>'Explore “'+t+'” step by step',pro:'Estimate by Claude, an AI model, not calibrated.',virg:n=>String(n),
niv:['not exposed','minimal exposure','exposed, level 1 of 4','exposed, level 2 of 4','exposed, level 3 of 4','exposed, level 4 of 4'],
metiers:'Jobs',evs:'Events',groupe:'Group of occupations',autre:'Other name for: ',rappr:'Matched to: ',rien:'Nothing found. Try another word.',
votre:'Your job',allumes:(n,v)=>'<b>'+n+' events</b> stay lit in the cloud: those of “'+v+'”.',sur1:'out of 1',
oit:'Share of tasks generative AI could do (ILO, 2025). Exposed does not mean replaced.',taches:'My tasks step by step',pas:'Explore step by step',changer:'Close',
nouveau:'New',depuis:(n,j)=>n?n+' new item'+(n>1?'s':'')+' since your visit on '+j:'Nothing new since your visit on '+j,depuis0:n=>n+' chances re-estimated since 4 December',
averif:n=>n+' event'+(n>1?'s':'')+' to check'}"""

def ecrire(nom, data, L):
    js = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    (DIST / nom).write_text('window.BASCULE_ACCUEIL=' + js[:-1] + ',"L":' + L.replace('__N__', str(len(data['ev']))) + '};\n', encoding='utf-8')

for x in ev:
    x['w'] = 1 if x['c'] == 'faible' else 0
data = {'asof': '2026-12-24', 'fam': fam, 'ev': ev, 'mv': mv, 'nv': nv, 'fn': fn}
ecrire('accueil-vivant-data.js', data, L_FR)

# Anglais : mêmes identifiants et mêmes chiffres, libellés de la couche anglaise déjà publiée.
def en_ev(x):
    e = den['ev'][x['id']]
    issue = max(e['is'], key=lambda i: i['p'])['s'] if e.get('is') else ''
    return dict(x, t=e['t'], d=e.get('d', ''), e=e.get('ech', ''), c=e.get('cf') or '', i=issue)
cqen = {c['id']: c['t'] for c in den['cq']}
fnen = {f['id']: f['t'] for f in den['fn']}
NV_EN = {'/scenarios/sc-047': ('Driverless cars: 68% fewer crashes than humans, says an independent institute', 'Measure'),
         '/scenarios/sc-041': ('Humanoid robots: almost four times as many shipments in a year', 'Measure'),
         '/scenarios/sc-038': ('China authorises the sale of a brain-computer implant', 'Signals'),
         '/sujets/correction-des-failles': ('Finding flaws is faster than fixing them', 'Hypothesis'),
         '/sujets/jeunes-metiers-exposes': ('Young people leave exposed careers before the jobs are lost', 'Hypothesis'),
         '/sujets/responsables-sans-comprendre': ('Accountable without understanding', 'Hypothesis'),
         '/sujets/electricite-sous-condition': ('Electricity granted on conditions', 'Hypothesis'),
         '/scenarios/sc-013': ('EU businesses: one in three now uses AI, up from one in five a year earlier', 'Measure'),
         '/scenarios/sc-094': ('Software flaws: AI finds them at scale, fixing only partly keeps up', 'Measure'),
         '/scenarios/sc-134': ('Singapore: more AI-adopting firms report cutting headcount', 'Measure'),
         '/scenarios/sc-129': ('In Switzerland, generative AI may have added 0.8 points of unemployment', 'Measure'),
         '/scenarios/sc-005': ('Recursive explosion: the observatory’s first estimate', 'Estimate'),
         '/scenarios/sc-137': ('At work, two in three AI users rely on tools their employer does not provide', 'Measure'),
         '/scenarios/sc-008': ('At Anthropic, 43,000 agents in October; AI leads about half of research (51% at the end of November)', 'Measure'),
         '/sujets/dirigeants-exposes': ('Business leaders, the next ones exposed?', 'Hypothesis'),
         '/scenarios/sc-126': ('IGF in Nairobi: agents, safety and global governance', 'Signals'),
         '/scenarios/sc-140': ('China: barely 37% of AI compute actually used', 'Measure'),
         '/sujets/frontieres-technologiques': ('29 new futures: technology frontiers', 'Scenarios'),
         '/sujets/opacite-humaine': ('The end of human opacity?', 'File'),
         '/scenarios/sc-001': ('Do models judge a research lead better than experts?', 'Measure'),
         '/scenarios/sc-097': ('Obama: as early as 2015, Musk warned him about the risk of general AI', 'Testimony'),
         '/scenarios/sc-067': ('France’s family benefits fund scores 13 million recipients a month with an algorithm', 'Measure'),
         '/scenarios/sc-027': ('Open-weight models: up to 79% of usage on OpenRouter', 'Measure')}
nven = []
for n in nv:
    if n['u'] in NV_EN and (DIST / 'en' / (n['u'].lstrip('/') + '.html')).exists():
        nven.append({'j': n['j'], 't': NV_EN[n['u']][0], 'u': '/en' + n['u'], 'k': NV_EN[n['u']][1]})
for x in ev:
    assert (DIST / 'en/evenements' / (x['id'].lower() + '.html')).exists(), x['id']
data_en = {'asof': data['asof'],
           'fam': [dict(f, t=cqen[f['id']], c=COURT_EN[f['id']]) for f in fam],
           'ev': [en_ev(x) for x in ev],
           'mv': [dict(m, t=den['ev'][m['id']]['t']) for m in mv],
           'nv': nven,
           'fn': {k: dict(v, t=fnen[k]) for k, v in fn.items()}}
ecrire('accueil-vivant-data-en.js', data_en, L_EN)

bloc = (pathlib.Path(__file__).parent / 'accueil_vivant_bloc.html').read_text(encoding='utf-8')
haut, bas = bloc.split('<!-- COUPE -->')
H0, H1, B0, B1 = '<!-- BASCULE VIVANT HAUT START -->', '<!-- BASCULE VIVANT HAUT END -->', '<!-- BASCULE VIVANT BAS START -->', '<!-- BASCULE VIVANT BAS END -->'
for page in ('index.html', 'en.html'):
    t = (DIST / page).read_text(encoding='utf-8')
    t = re.sub(re.escape(H0) + '.*?' + re.escape(H1) + '\n?', '', t, flags=re.S)
    t = re.sub(re.escape(B0) + '.*?' + re.escape(B1) + '\n?', '', t, flags=re.S)
    a = t.index(' <details class="pas" id="premier-pas">')
    t = t[:a] + H0 + haut.strip('\n') + H1 + '\n' + t[a:]
    assert t.count('<!-- BASCULE TOP3 START -->') == 1
    t = t.replace('<!-- BASCULE TOP3 START -->', B0 + bas.strip('\n') + B1 + '\n<!-- BASCULE TOP3 START -->', 1)
    (DIST / page).write_text(t, encoding='utf-8')
print(len(ev), 'événements,', len(mv), 'réestimations,', len(nv), 'entrées')
