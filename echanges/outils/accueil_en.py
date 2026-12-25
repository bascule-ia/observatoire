"""Accueil anglais de Bascule IA (en.html), reconstruit à chaque passage depuis l'accueil français.

Appelé par langues_en.py. Produit dans le dossier dist :
- en.html : même page que index.html (même présentation, même script), textes traduits par la
  mémoire, chaînes du script traduites par la table SCRIPT ci-dessous ;
- explorateur-horizontal-data-en.json : les seuls champs que l'accueil affiche, traduits ;
- data/metiers-en.json : noms anglais des métiers (ESCO, traduction/esco-en.json) et scénarios traduits.
Un texte sans traduction est signalé dans le rapport ; rien n'est publié à moitié français :
si une chaîne manque, en.html n'est pas réécrit et le rapport le dit.
Les anciennes adresses de l'accueil anglais (#src-…, #subjects, #s-…, #sc-…, #f-…) mènent à
/en/bibliotheque, où ces repères existent ; #EVT-… et #EVP-… mènent à la fiche anglaise de l'événement.
"""
import json
import pathlib
import re

import traduire_en as T

ESCO = pathlib.Path(__file__).resolve().parents[2] / 'traduction' / 'esco-en.json'

# Chaînes du script de l'accueil : (français exact dans index.html, anglais).
SCRIPT = [
    ("location.replace(\"bibliotheque\"+h)", "location.replace(\"/en/bibliotheque\"+h)"),
    ("location.replace(\"arbre.html\"+h)",
     "location.replace(/^#EV[TP]-/i.test(h)?\"/en/evenements/\"+h.slice(1).toLowerCase():\"/en/bibliotheque\"+h)"),
    ("const pl=(n,w)=>n+' '+(n>1?w.split(' ').map(x=>x+'s').join(' '):w);",
     "const pl=(n,w)=>n+' '+(n>1?w+'s':w);"),
    ("if(p==null)return 'non estimée';if(p>=95)return 'quasi certain';if(p<=5)return 'très peu probable';",
     "if(p==null)return 'not estimated';if(p>=95)return 'almost certain';if(p<=5)return 'very unlikely';"),
    ("return n<=1?'environ 1 chance sur 10':'environ '+n+' chances sur 10'",
     "return n<=1?'about 1 chance in 10':'about '+n+' chances in 10'"),
    ("txt:'issue la plus probable : '+m.s", "txt:'most likely outcome: '+m.s"),
    ("t:'Dans les entreprises : '+id.slice(3),r:'Effets des pratiques de cette fonction sur cet enjeu.'",
     "t:'In companies: '+id.slice(3),r:'Effects of this function’s practices on this issue.'"),
    ("{t:'Autres'}", "{t:'Other'}"),
    ("[['mode','Votre angle'],['cq','L’enjeu'],['ch','Par où'],['ev','Ce qui peut arriver'],['res','Ce que ça change']]",
     "[['mode','Your angle'],['cq','The issue'],['ch','Through what'],['ev','What may happen'],['res','What it changes']]"),
    ("[['mode','Votre angle'],['fn','Le métier'],['pr','La tâche'],['ch','La décision'],['ev','Ce qui peut arriver'],['res','Ce que ça change']]",
     "[['mode','Your angle'],['fn','The job'],['pr','The task'],['ch','The decision'],['ev','What may happen'],['res','What it changes']]"),
    ("S.mode==='act'?'Mon activité':'La société'", "S.mode==='act'?'My work':'Society'"),
    ("[['cq','Par conséquence','Qu’est-ce qui peut changer pour nous ?','Emploi, revenus, pouvoir, santé… quinze familles d’effets.'],['act','Par activité','Qu’est-ce qui peut changer dans mon activité ?','Votre métier parmi plus de 3 000, et ce que l’IA peut y changer.']]",
     "[['cq','By consequence','What could change for us?','Jobs, income, power, health… fifteen families of effects.'],['act','By activity','What could change in my work?','Your job among more than 3,000, and what AI can change in it.']]"),
    ("${esc(l)}${v?' : '+esc(v)+', changer ce choix':''}", "${esc(l)}${v?': '+esc(v)+', change this choice':''}"),
    ("probabilite:'La chance qu’une chose arrive, de 0 % (jamais) à 100 % (sûr). 50 %, c’est une chance sur deux, comme pile ou face.'",
     "probabilite:'The chance that something happens, from 0% (never) to 100% (certain). 50% is a one-in-two chance, like heads or tails.'"),
    ("evenement:'Un fait précis que l’on pourra vérifier à une date donnée. Par exemple : « au moins 25 % des grandes entreprises recrutent avec l’IA en 2027 ».'",
     "evenement:'A precise fact that can be checked on a given date. For example: “at least 25% of large companies recruit with AI in 2027”.'"),
    ("fourchette:'L’écart entre l’estimation la plus basse et la plus haute. Plus elle est large, moins on est sûr.'",
     "fourchette:'The gap between the lowest and the highest estimate. The wider it is, the less sure we are.'"),
    ("confiance:'À quel point les sources sont solides pour faire cette estimation : faible, moyenne ou forte.'",
     "confiance:'How solid the sources are for making this estimate: low, medium or high.'"),
    ("echeance:'La date à laquelle on saura si l’événement s’est produit.'",
     "echeance:'The date by which we will know whether the event has happened.'"),
    ("chemin:'Une décision possible face à l’IA, et ce qu’elle entraîne. Il y a toujours plusieurs chemins, y compris ne rien changer.'",
     "chemin:'A possible decision in response to AI, and what it leads to. There are always several pathways, including changing nothing.'"),
    ("acteur:'Une personne ou une organisation qui a le pouvoir d’agir : une entreprise, un ministère, un syndicat, une autorité de contrôle…'",
     "acteur:'A person or organisation with the power to act: a company, a ministry, a union, a regulator…'"),
    ("attribuable:'La part d’un changement qui vient vraiment de l’IA, et pas d’autre chose comme la crise ou les prix.'",
     "attribuable:'The share of a change that really comes from AI, and not from something else such as a downturn or prices.'"),
    ("h='Quel est votre métier ?'", "h='What is your job?'"),
    ("<label for=\"cherche-m\">Tapez le nom de votre métier</label><input id=\"cherche-m\" type=\"search\" placeholder=\"Infirmier, comptable, chauffeur, enseignant…\"",
     "<label for=\"cherche-m\">Type the name of your job</label><input id=\"cherche-m\" type=\"search\" placeholder=\"Nurse, accountant, driver, teacher…\""),
    ("h='Quelle tâche ?';aide='Choisissez ce qui se fait au quotidien dans ce métier.'",
     "h='Which task?';aide='Choose what is done day to day in this job.'"),
    ("pl(p.ch.length,'décision possible')", "pl(p.ch.length,'possible decision')"),
    ("h='Quel enjeu vous intéresse ?';aide='Quinze familles d’effets possibles de l’IA sur la société.'",
     "h='Which issue interests you?';aide='Fifteen families of possible effects of AI on society.'"),
    ("pl(g.ev.length,'événement chiffré')", "pl(g.ev.length,'quantified event')"),
    ("h='Que décide l’organisation face à l’IA ?';aide='Pour cette tâche, plusieurs décisions sont possibles. Chacune ouvre un '+g('chemin','chemin')+' différent.'",
     "h='What does the organisation decide in response to AI?';aide='For this task, several decisions are possible. Each one opens a different '+g('pathway','chemin')+'.'"),
    ("c.ev.length?pl(c.ev.length,'événement chiffré'):'Pas encore d’événement chiffré propre'",
     "c.ev.length?pl(c.ev.length,'quantified event'):'No quantified event of its own yet'"),
    ("h='Par où cet effet peut-il passer ?';aide='Les événements de cet enjeu, regroupés selon le domaine où ils se jouent.'",
     "h='Through what can this effect pass?';aide='The events for this issue, grouped by the area where they play out.'"),
    ("pl(g.ev.length,'événement')", "pl(g.ev.length,'event')"),
    ("h='Qu’est-ce qui peut arriver ?';aide='Chaque '+g('événement','evenement')+' est précis et daté. Le chiffre est sa '+g('probabilité','probabilite')+' : la chance qu’il se produise, selon les sources réunies.'",
     "h='What may happen?';aide='Each '+g('event','evenement')+' is precise and dated. The figure is its '+g('probability','probabilite')+': the chance that it happens, according to the sources gathered.'"),
    ("note='Ce chemin n’a pas encore d’événement chiffré à lui seul. Voici ce qui concerne toute la tâche, quel que soit le choix.'",
     "note='This pathway has no quantified event of its own yet. Here is what concerns the whole task, whatever the choice.'"),
    ("`<b>${q.p} %</b> ${mots(q.p)} · ${esc(e.ech||'')}`:'Probabilité non estimée'",
     "`<b>${q.p}%</b> ${mots(q.p)} · ${esc(e.ech||'')}`:'Probability not estimated'"),
    ("<summary>Ou parcourir les douze fonctions communes à toute organisation</summary>",
     "<summary>Or browse the twelve functions common to every organisation</summary>"),
    ("'<p class=\"small\">Non documenté à ce jour.</p>'", "'<p class=\"small\">Not documented to date.</p>'"),
    ("esc(c.st||'niveau de preuve non établi')", "esc(c.st||'level of evidence not established')"),
    ("'<p><b>Sur ce chemin :</b> '", "'<p><b>On this pathway:</b> '"),
    ("`<p class=\"note\">Le chemin « ${esc(c.t)} » n’a pas encore d’événement chiffré propre. Cet événement concerne toute la tâche, quel que soit le choix.</p>`",
     "`<p class=\"note\">The pathway “${esc(c.t)}” has no quantified event of its own yet. This event concerns the whole task, whatever the choice.</p>`"),
    ("`<p class=\"note\">Événement suivi sur le chemin « ${esc(c.t)} »${c.r?' : '+esc(c.r.replace(/\\.$/,''))+'.':'.'}</p>`",
     "`<p class=\"note\">Event tracked on the pathway “${esc(c.t)}”${c.r?': '+esc(c.r.replace(/\\.$/,''))+'.':'.'}</p>`"),
    ("<p class=\"small\" style=\"margin:0 0 6px\">Ce qui peut arriver</p>", "<p class=\"small\" style=\"margin:0 0 6px\">What may happen</p>"),
    ("<span class=\"pc\">${q.p} %</span>", "<span class=\"pc\">${q.p}%</span>"),
    ("aria-label=\"${q.p} %, fourchette ${q.lo} à ${q.hi} %\"", "aria-label=\"${q.p}%, range ${q.lo} to ${q.hi}%\""),
    ("${g('Fourchette','fourchette')} de jugement ${q.lo} à ${q.hi} % · ${g('confiance','confiance')} ${esc(e.cf||'non précisée')} · ${g('échéance','echeance')} : ${esc(e.ech||'')}",
     "Judgement ${g('range','fourchette')} ${q.lo} to ${q.hi}% · ${g('confidence','confiance')} ${esc(e.cf||'not specified')} · ${g('deadline','echeance')}: ${esc(e.ech||'')}"),
    ("'<p class=\"small\">Probabilité non estimée.</p>'", "'<p class=\"small\">Probability not estimated.</p>'"),
    ("<h3>Ce que cela peut apporter</h3>", "<h3>What it may bring</h3>"),
    ("<h3>Ce que cela peut coûter</h3>", "<h3>What it may cost</h3>"),
    ("<h3>Qui est touché, et quand</h3>", "<h3>Who is affected, and when</h3>"),
    ("'<p class=\"small\">Ampleur non établie par les données disponibles.</p>'", "'<p class=\"small\">Scale not established by the available data.</p>'"),
    ("<h3>Qui peut agir</h3><p class=\"small\">Les ${g('acteurs','acteur')} nommés pour leur capacité d’agir.</p>",
     "<h3>Who can act</h3><p class=\"small\">The ${g('actors','acteur')} named for their capacity to act.</p>"),
    ("a.n==='non applicable'", "a.n==='not applicable'"),
    ("/^titulaire/i.test(a.n)?'Titulaire non confirmé':a.n", "/^office holder/i.test(a.n)?'Office holder not confirmed':a.n"),
    ("`<p class=\"note\">Ce que les chiffres ne disent pas : ${", "`<p class=\"note\">What the figures do not say: ${"),
    ("data-back=\"ev\">Voir un autre événement</button><button class=\"btn\" data-back=\"ch\">Changer de ${S.mode==='act'?'décision':'chemin'}</button><a class=\"btn\" href=\"arbre#${esc(S.ev)}\">Fiche complète et sources</a>",
     "data-back=\"ev\">See another event</button><button class=\"btn\" data-back=\"ch\">Change ${S.mode==='act'?'decision':'pathway'}</button><a class=\"btn\" href=\"/en/evenements/${esc(S.ev.toLowerCase())}\">Full sheet and sources</a>"),
    ("'Touchez une étape de la ligne pour changer ce choix.'", "'Tap a step on the line to change this choice.'"),
    ("fetch('data/metiers.json')", "fetch('/data/metiers-en.json')"),
    ("const NIV=['Non exposé','Exposition minimale','Exposé, niveau 1 sur 4','Exposé, niveau 2 sur 4','Exposé, niveau 3 sur 4','Exposé, niveau 4 sur 4 (le plus fort)'];",
     "const NIV=['Not exposed','Minimal exposure','Exposed, level 1 of 4','Exposed, level 2 of 4','Exposed, level 3 of 4','Exposed, level 4 of 4 (highest)'];"),
    ("x[3]==='g'?'Groupe de métiers':x[4]?(x[5]==='e'?'Autre nom de : ':'Rapproché de : ')+esc(x[4]):esc(d.g[x[1]].fr)",
     "x[3]==='g'?'Occupation group':x[4]?(x[5]==='e'?'Other name for: ':'Matched to: ')+esc(x[4]):esc(d.g[x[1]].fr)"),
    ("'<li class=\"small\">Aucun métier trouvé. Essayez un autre mot.</li>'", "'<li class=\"small\">No job found. Try another word.</li>'"),
    ("const virg=n=>String(n).replace('.',',');", "const virg=n=>String(n);"),
    ("'<h4 style=\"margin:18px 0 4px\">Ce que l’on observe déjà : l’usage réel de Claude</h4>'",
     "'<h4 style=\"margin:18px 0 4px\">What is already observed: actual use of Claude</h4>'"),
    ("<span class=\"mots\">sur 1</span>", "<span class=\"mots\">out of 1</span>"),
    ("aria-label=\"Usage observé ${virg(v)} sur 1\"", "aria-label=\"Observed use ${virg(v)} out of 1\""),
    ("<span>0 · pas d’usage observé</span><span>1 · tout le métier</span>", "<span>0 · no observed use</span><span>1 · the whole job</span>"),
    ("Part du temps de travail de ce métier pour laquelle des personnes utilisent déjà Claude dans leur travail (usage qui fait la tâche compté en entier, usage qui aide compté pour moitié). Mesure publiée par Anthropic, l’entreprise qui fait Claude, sur des conversations d’août et novembre 2025, pour ${ak==='e'?'le métier américain équivalent':ak==='p'?'le métier américain le plus proche':'un métier américain voisin, plus large ou plus étroit'}. Elle ne dit rien de ce qui se passe en France.",
     "Share of this job’s working time for which people already use Claude in their work (use that does the task counted in full, use that helps counted as half). Measurement published by Anthropic, the company that makes Claude, on conversations from August and November 2025, for ${ak==='e'?'the equivalent US occupation':ak==='p'?'the closest US occupation':'a neighbouring US occupation, broader or narrower'}. It says nothing about what is happening in France."),
    ("${l('Ce qu’il dit :',r.dit||v.m)}${l('Sa limite :',v.o)}${l('Porté par :',r.par)}${l('Échéance :',r.ech)}${l('Probabilité publiée :',r.p)}${r.p?'':'<p class=\"small\">Pas de probabilité calibrée pour ce scénario.</p>'}${r.ref?`<p class=\"small\">Référence : ",
     "${l('What it says:',r.dit||v.m)}${l('Its limit:',v.o)}${l('Put forward by:',r.par)}${l('Deadline:',r.ech)}${l('Published probability:',r.p)}${r.p?'':'<p class=\"small\">No calibrated probability for this scenario.</p>'}${r.ref?`<p class=\"small\">Reference: "),
    ("rel=\"noopener\" target=\"_blank\">lire</a>", "rel=\"noopener\" target=\"_blank\">read</a>"),
    ("'<h4 style=\"margin:18px 0 4px\">Les scénarios qui concernent ce métier</h4>'", "'<h4 style=\"margin:18px 0 4px\">The scenarios that concern this job</h4>'"),
    ("`<p class=\"small\" style=\"margin:0\">Liés par le site aux tâches de « ${esc(f.t)} » :</p>", "`<p class=\"small\" style=\"margin:0\">Linked by the site to the tasks of “${esc(f.t)}”:</p>"),
    ("`<p class=\"small\" style=\"margin:0\">Rapprochés de ce groupe de métiers (proposition de Bascule IA, à relire) :</p>",
     "`<p class=\"small\" style=\"margin:0\">Matched to this occupation group (Bascule IA proposal, to be reviewed):</p>"),
    ("`<p class=\"small\" style=\"margin:0\">Sur l’emploi en général :</p>", "`<p class=\"small\" style=\"margin:0\">On employment in general:</p>"),
    ("<p class=\"small\" style=\"margin:0\">Groupe de métiers : ${esc(x.fr)} (code international ${c})</p>",
     "<p class=\"small\" style=\"margin:0\">Occupation group: ${esc(x.fr)} (international code ${c})</p>"),
    ("<span class=\"mots\">sur 1 · ${esc(NIV[x.gr])}</span>", "<span class=\"mots\">out of 1 · ${esc(NIV[x.gr])}</span>"),
    ("aria-label=\"Exposition moyenne ${virg(x.s)} sur 1\"", "aria-label=\"Average exposure ${virg(x.s)} out of 1\""),
    ("<span>0 · peu exposé</span><span>1 · très exposé</span>", "<span>0 · slightly exposed</span><span>1 · highly exposed</span>"),
    ("Pour chacune des ${x.n} tâches de ce groupe, l’OIT estime la part que l’IA générative pourrait faire, de 0 (rien) à 1 (tout) ; le trait noir est la moyenne, la ligne fine dessous l’écart entre les tâches. La couleur dit le degré d’exposition, pas si c’est bon ou mauvais. <b>Exposé ne veut pas dire remplacé</b> : c’est un potentiel technique, pas une prévision de pertes d’emploi.",
     "For each of the ${x.n} tasks in this group, the ILO estimates the share that generative AI could do, from 0 (nothing) to 1 (everything); the black mark is the average, the thin line below the spread between tasks. The colour shows the degree of exposure, not whether it is good or bad. <b>Exposed does not mean replaced</b>: it is a technical potential, not a forecast of job losses."),
    ("`<p class=\"note\">Dans ce site, ce métier se rattache à la fonction « ${esc(f.t)} » (rapprochement proposé par Bascule IA).</p><p><button class=\"btn plein\" type=\"button\" data-fnm=\"${f.id}\">Voir les tâches et décisions de « ${esc(f.t)} »</button></p>`",
     "`<p class=\"note\">On this site, this job is attached to the function “${esc(f.t)}” (match proposed by Bascule IA).</p><p><button class=\"btn plein\" type=\"button\" data-fnm=\"${f.id}\">See the tasks and decisions of “${esc(f.t)}”</button></p>`"),
    ("`<p class=\"note\">Vous pouvez poursuivre la ligne par un enjeu qui concerne ce métier.</p><p>",
     "`<p class=\"note\">You can continue the line through an issue that concerns this job.</p><p>"),
    ("style=\"margin:0 8px 8px 0\">Poursuivre par « ${esc(c.t)} »</button>", "style=\"margin:0 8px 8px 0\">Continue with “${esc(c.t)}”</button>"),
    ("<p class=\"src-m\">Source : OIT, <a href=\"https://doi.org/10.54394/HETP0387\" rel=\"noopener\">Generative AI and Jobs</a>, 2025 (CC BY 4.0) ; adaptation non approuvée par l’OIT. Noms des métiers : <a href=\"https://esco.ec.europa.eu/fr\" rel=\"noopener\">ESCO</a>, Commission européenne. Usage observé : <a href=\"https://www.anthropic.com/research/labor-market-impacts\" rel=\"noopener\">Anthropic Economic Index</a>, mars 2026 (CC BY) ; correspondance avec les métiers américains : table ESCO–O*NET (ESCO et ministère du Travail américain, 2022).</p>",
     "<p class=\"src-m\">Source: ILO, <a href=\"https://doi.org/10.54394/HETP0387\" rel=\"noopener\">Generative AI and Jobs</a>, 2025 (CC BY 4.0); adaptation not approved by the ILO. Job names: <a href=\"https://esco.ec.europa.eu/en\" rel=\"noopener\">ESCO</a>, European Commission. Observed use: <a href=\"https://www.anthropic.com/research/labor-market-impacts\" rel=\"noopener\">Anthropic Economic Index</a>, March 2026 (CC BY); mapping to US occupations: ESCO–O*NET table (ESCO and US Department of Labor, 2022).</p>"),
    ("fetch('explorateur-horizontal-data.json')", "fetch('/explorateur-horizontal-data-en.json')"),
    ("'<p class=\"note\">Les données n’ont pas pu être chargées. Rechargez la page.</p>'", "'<p class=\"note\">The data could not be loaded. Reload the page.</p>'"),
]

FRANCAIS_JS = re.compile(r"[éèàùâêîôûçœÉÈÀ]|\b(?:le|la|les|des|du|une|est|pas|sur|pour|dans|avec|sans|cette|chemin|métier)\b")


def _tr(x, fr_en, rempl, motifs, manque, ou):
    """Traduction d'un texte du jeu de données ; None et signalement s'il reste du français."""
    if not isinstance(x, str):
        return x
    n = T.norm(x)
    if not n:
        return x
    t = T.traduire_texte(n, fr_en, rempl, motifs)
    if t is None:
        manque.setdefault(n, set()).add(ou)
        return x
    return t


def donnees(dist, fr_en, rempl, motifs, manque):
    d = json.loads((dist / 'explorateur-horizontal-data.json').read_text(encoding='utf-8'))
    tr = lambda x: _tr(x, fr_en, rempl, motifs, manque, 'explorateur-horizontal-data-en.json')  # noqa: E731
    garde = lambda o, cles: {k: o[k] for k in cles if k in o}  # noqa: E731
    out = {'fn': [], 'cq': [], 'chem': {}, 'ev': {}, 'dec': {}, 'scs': {}, 'evChem': d.get('evChem', {})}
    for f in d['fn']:
        g = garde(f, ('id',))
        g['t'] = tr(f['t'])
        g['pr'] = []
        for p in f['pr']:
            q = garde(p, ('id', 'ch', 'sc'))
            q['t'] = tr(p['t'])
            q['rep'] = [dict(r, w=tr(r.get('w'))) for r in p.get('rep', [])]
            g['pr'].append(q)
        out['fn'].append(g)
    for c in d['cq']:
        out['cq'].append(dict(garde(c, ('id', 'ev')), t=tr(c['t'])))
    for k, c in d['chem'].items():
        x = garde(c, ('ev', 'nat'))
        for f in ('t', 'r'):
            if f in c:
                x[f] = tr(c[f])
        if 'th' in c:  # « fonction · pratique » : chaque moitié traduite
            x['th'] = ' · '.join(tr(s) for s in c['th'].split(' · '))
        out['chem'][k] = x
    for k, e in d['ev'].items():
        x = garde(e, ('id', 'p', 'r'))
        for f in ('t', 'd', 'ech', 'cf', 'qui', 'quand'):
            if f in e:
                x[f] = tr(e[f])
        if e.get('is'):
            x['is'] = [dict(i, s=tr(i.get('s'))) for i in e['is']]
        for f in ('pos', 'neg'):
            if e.get(f):
                x[f] = [{'t': tr(i.get('t')), 'st': tr(i.get('st'))} for i in e[f]]
        if e.get('hl'):
            x['hl'] = {'g': tr(e['hl'].get('g'))}
        if e.get('act'):
            x['act'] = [{'n': tr(a.get('n')), 'r': tr(a.get('r'))} for a in e['act']]
        if e.get('lim'):
            x['lim'] = [{'t': tr(i.get('t'))} for i in e['lim']]
        out['ev'][k] = x
    for k, v in d['dec'].items():
        out['dec'][k] = {'qd': [tr(q) for q in v.get('qd') or []]}
    for k, v in d.get('scs', {}).items():
        out['scs'][k] = {f: tr(v[f]) for f in ('t', 'm', 'o') if f in v}
    return out


def metiers(dist, fr_en, rempl, motifs, manque):
    src = dist / 'data' / 'metiers.json'
    if not src.exists():
        return None
    d = json.loads(src.read_text(encoding='utf-8'))
    esco = json.loads(ESCO.read_text(encoding='utf-8')) if ESCO.exists() else {}
    tr = lambda x: _tr(x, fr_en, rempl, motifs, manque, 'data/metiers-en.json')  # noqa: E731
    g = {}
    for c, v in d['g'].items():
        en = (esco.get(c) or {}).get('en')
        if not en:
            manque.setdefault(v['fr'], set()).add('data/metiers-en.json (ESCO)')
        g[c] = dict(v, fr=en or v['fr'])  # clé « fr » gardée : le script de l'accueil la lit
    autres = dist / 'data' / 'metiers-autres-noms.json'
    autres = {n['fr']: n['en'] for n in json.loads(autres.read_text(encoding='utf-8'))['noms']} if autres.exists() else {}
    m = []
    for x in d['m']:  # [nom, code] ou [nom, code, usage, genre] ou [nom, code, usage, genre, métier visé, source]
        nom, code = x[0], x[1]
        if len(x) > 4:  # autre nom (metiers-autres-noms.json) : nom anglais de la table, métier visé en anglais
            vers = g[code]['fr'] if x[4] == d['g'][code]['fr'] else ((esco.get(code) or {}).get('metiers') or {}).get(x[4])
            if autres.get(nom) and vers:
                m.append([autres[nom]] + x[1:4] + [vers, x[5]])
            continue
        if x[3:4] == ['g']:
            m.append([g[code]['fr']] + x[1:])
            continue
        en = ((esco.get(code) or {}).get('metiers') or {}).get(nom)
        if en:  # un métier sans libellé anglais ESCO n'est pas proposé
            m.append([en] + x[1:])
    vus, m2 = set(), []
    for x in m:
        if (x[0], x[1]) not in vus:
            vus.add((x[0], x[1]))
            m2.append(x)
    meta = dict(d['meta'])
    sc = {}
    for k, v in meta.get('sc', {}).items():
        y = dict(v)
        for f in ('t', 'dit', 'par', 'ech', 'p'):
            if isinstance(v.get(f), str):
                y[f] = tr(v[f])
        if v.get('ref'):
            y['ref'] = dict(v['ref'], d=tr(v['ref'].get('d')))
        sc[k] = y
    meta['sc'] = sc
    meta['avertissement'] = 'Adaptation of ILO work (translation and grouping). It was not prepared, reviewed or approved by the ILO.'
    meta.pop('sources', None)
    return {'meta': meta, 'g': g, 'm': m2}


def page(dist, fr_en, rempl, motifs, manque, entete):
    texte = (dist / 'index.html').read_text(encoding='utf-8')
    # Sans le marqueur des pages créées : si une chaîne manque un jour, l'accueil anglais
    # précédent reste en ligne au lieu d'être retiré.
    texte = entete(texte, 'index.html', 'en.html').split('\n', 1)[1]
    texte = T.traduire_page(texte, fr_en, rempl, motifs, manque, 'en.html')
    texte = texte.replace('Bascule<span>AI</span>', 'Bascule<span>IA</span>')  # nom propre du logo
    absentes = []
    for fr, en in SCRIPT:
        if fr in texte:
            texte = texte.replace(fr, en)
        else:
            absentes.append(fr[:80])
    # Contrôle : aucune chaîne française ne doit rester dans les scripts.
    reste = []
    for s in re.findall(r'<script>(.*?)</script>', texte, re.S):
        for lit in re.findall(r"'(?:[^'\\\n]|\\.)*'|`(?:[^`\\]|\\.)*`", s):
            for seg in re.split(r'\$\{[^}]*\}|<[^>]+>', lit[1:-1]):
                seg = seg.strip()
                if seg and FRANCAIS_JS.search(seg) and not re.fullmatch(r'[\w-]+', seg):
                    reste.append(seg)
    for x in absentes:
        manque.setdefault('script (chaîne introuvable dans index.html) : ' + x, set()).add('en.html')
    for x in reste:
        manque.setdefault('script : ' + x, set()).add('en.html')
    return texte, not (absentes or reste)


def construire(dist, fr_en, rempl, motifs, manque, entete):
    """Écrit les fichiers de l'accueil anglais ; renvoie True si en.html a été réécrit."""
    if not (dist / 'index.html').exists() or not (dist / 'explorateur-horizontal-data.json').exists():
        return False
    m_page, m_donnees = {}, {}
    strict, T.STRICT = T.STRICT, True
    try:
        texte, ok = page(dist, fr_en, rempl, motifs, m_page, entete)
        d = donnees(dist, fr_en, rempl, motifs, m_donnees)
        mt = metiers(dist, fr_en, rempl, motifs, m_donnees)
    finally:
        T.STRICT = strict
    for k, v in list(m_page.items()) + list(m_donnees.items()):
        manque.setdefault(k, set()).update(v)
    if m_page or m_donnees or not ok:
        return False
    (dist / 'explorateur-horizontal-data-en.json').write_text(
        json.dumps(d, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    if mt:
        (dist / 'data' / 'metiers-en.json').write_text(
            json.dumps(mt, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    (dist / 'en.html').write_text(texte, encoding='utf-8')
    return True
