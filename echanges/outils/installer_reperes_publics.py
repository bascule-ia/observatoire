"""Raccords de restitution sourcés, sans altération des estimations de référence."""
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[2]
p=ROOT/'dist/index.html'
html=p.read_text(encoding='utf-8')
html=re.sub(r'<aside>.*?</aside>', '', html, count=1, flags=re.S)
html=html.replace("  $('#nev').textContent=d.meta.n;", '')
html=re.sub(r'\$\{\(D\.fiches\[e\.id\]\|\|\[\]\)\.length\?`<button class="more"[^>]*>.*?</button>`:\x27\x27\}', '', html)
if 'src="reperes-publics.js"' not in html:
    html,n=re.subn(r'<script src="explorateur-horizontal-data\.js(\?[^"]*)?">',lambda m:'<script src="reperes-publics.js"></script>\n'+m[0],html,count=1)
    assert n==1,'balise des données introuvable : reperes-publics.js non inséré'
if 'id:\'perspective:SC-004\'' not in html:
    marker="  list.sort((a,b)=>"
    pos=html.index(marker)
    html=html[:pos]+"  if(['CQ-SANTE','CQ-SCIENCES'].includes(g.id))list.push({id:'perspective:SC-004',t:'Découvertes accélérées et nouveaux traitements',ctx:'Hypothèse de Dario Amodei',r:'Recherche et nouveaux soins',dec:null,ev:[],own:false,perspective:'sante'});\n  if(g.id==='CQ-POUVOIR')list.push({id:'perspective:transparence',t:'Transparence et pouvoir d’analyse',ctx:'Accès aux données et vérification',r:'Qui peut analyser, vérifier et contester ?',dec:null,ev:[],own:false,perspective:'transparence'});\n"+html[pos:]
html=html.replace("  let c3='';", "  if(ch.perspective){if(ch.perspective==='transparence')renderTransparence(head);else renderPerspectiveSante(head);return}\n  let c3='';",1)
html=html.replace("  const act=e.act.slice(0,4);", "  const act=e.act.slice(0,4);\n  const pouvoirs=window.BasculeReperes?.carteLegislative(e)||'';",1)
html=html.replace('${dec&&dec.qd.length?`<h4>Qui décide sur ce chemin', '${pouvoirs}${dec&&dec.qd.length?`<h4>Qui peut agir sur ce chemin',1)
html=html.replace("  } else if(type==='ev')", "  } else if(type==='legislation'){k='Pouvoirs législatifs en France';t='Proposer, adopter et appliquer une loi';h=window.BasculeReperes.detailLegislatif()}\n  else if(type==='perspective'){k='Hypothèse de Dario Amodei';t=window.BasculeReperes.sante.titre;h=window.BasculeReperes.sante.detail()}\n  else if(type==='ev')",1)
html=html.replace("    if(c.own&&c.ev.length)", "    if(c.perspective==='transparence')h+='<p>Quatre possibilités : analyse partagée, accès restreint, transparence à sens unique et fausse impression de vérité.</p>';\n    else if(c.perspective)h+=window.BasculeReperes.sante.detail();\n    else if(c.own&&c.ev.length)",1)
marker='function sheetHTML(e,dec,wide){'
fonction='''function renderPerspectiveSante(head){
  const s=window.BasculeReperes.sante;
  $('#c3').innerHTML=head(3)+`<div class="node ev sel" data-f="perspective:sante" role="button" tabindex="0"><span class="tag2">Scénario de l’auteur</span><span class="nm">Cancers et prévention d’Alzheimer</span><p>${esc(s.resume)}</p><span class="rg">Probabilité non chiffrée par l’auteur</span></div>`;
  $('#c4').innerHTML=head(4)+`<div class="panel cq" id="n4"><h4>Bénéfices possibles</h4><p>De nouveaux traitements et moyens de prévention ; moins de maladie et davantage d’années en bonne santé.</p><h4>Risques et questions</h4><p>Résultats non confirmés chez les patients, effets indésirables, prix et accès inégal aux innovations.</p><p class="lim">Conséquences hypothétiques : leur ampleur n’est pas établie ici.</p></div>`;
  $('#c5').innerHTML=head(5)+`<div class="panel kv" id="n5"><h4>Qui ?</h4><p>Patients, proches, soignants et systèmes de santé.</p><h4>Quand ?</h4><p>${esc(s.horizon)}</p><h4>Combien ?</h4><p>Pas de nombre de patients ni d’effet attribuable à l’IA établis pour cette perspective.</p></div>`;
  $('#c6').innerHTML=head(6)+`<div class="panel" id="n6"><h4>Qui formule cette hypothèse ?</h4><p>${esc(s.auteur)}</p><h4>Qui peut faire avancer les soins ?</h4><p>Chercheurs et promoteurs : recherche et essais. Autorités compétentes : évaluation et autorisation. Acteurs publics et de santé : conditions d’accès aux soins.</p><p class="lim">La prédiction d’un dirigeant n’est pas une décision médicale.</p><a href="${s.source}" target="_blank" rel="noopener">Lire la source</a></div>`;
  $('#sheet').innerHTML='';requestAnimationFrame(links);
}
'''
if 'function renderPerspectiveSante(' not in html:
    html=html.replace(marker,fonction+'\n'+marker,1)
html=html.replace(marker,(ROOT/'echanges/outils/gabarit-transparence.js').read_text(encoding='utf-8')+'\n'+marker,1)
html=html.replace("  if(!t.dataset.ch&&!t.dataset.ev)derniereCarte=null;", "  if(!t.dataset.ch&&!t.dataset.ev&&!t.dataset.tr)derniereCarte=null;\n  if(t.dataset.tr){const id=t.dataset.tr;if(S.tr===id&&derniereCarte==='tr:'+id){openDrawer('transparence:'+id);return true}S.tr=id;derniereCarte='tr:'+id;render();document.querySelector('[data-tr=\"'+CSS.escape(id)+'\"]')?.focus({preventScroll:true});return true}",1)
html=html.replace('[data-f],[data-go],[data-ch],[data-ev],[data-k]', '[data-f],[data-go],[data-ch],[data-ev],[data-tr],[data-k]')
html=html.replace("  else if(type==='perspective')", "  else if(type==='transparence'){const x=window.BasculeReperes.transparence.find(x=>x.id===key);k='Transparence et pouvoir d’analyse';t=x.t;h=detailTransparence(x)}\n  else if(type==='perspective')",1)
html=html.replace("if(h==='extension'||/^EVT-TR-/.test(h))location.replace('exploration-detaillee.html#'+encodeURIComponent(h));", "if(h==='extension'||h==='transparence'||/^EVT-TR-/.test(h)){closeDrawer();S.mode='cq';S.cq='CQ-POUVOIR';S.ch='perspective:transparence';if(/^EVT-TR-/.test(h))S.tr=h;renderPicker();render()}")
html=html.replace('Chaque case ouvre son détail.', 'Pour un chemin ou un événement, cliquez une fois pour sélectionner, puis à nouveau pour ouvrir le détail.')
p.write_bytes(re.sub(r'(?m)^[ \t]+$', '', html).encode('utf-8'))
print('Interactions et repères publics installés, sans probabilité ajoutée.')
