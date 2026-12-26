const fs=require('fs');global.window={};
['./atlas-v13-data.js','./corrections-finales-data.js','./consequences-audit-data.js','./fiches-consolidees-data.js'].forEach(f=>require(process.cwd()+'/'+f.slice(2)));
// Même couche de corrections que la page détaillée (valeurs masquées, libellés requalifiés, « environ ») : une seule lecture, pas de copie.
require(process.cwd()+'/corrections-finales-lecture.js');global.document=global.document||{addEventListener(){},querySelector(){return null},querySelectorAll(){return []},readyState:"complete"};require(process.cwd()+"/consequences-lecture.js");
if(!window.BasculeConsequences||!window.BasculeCorrections)throw new Error('couche de corrections non chargée');
const NUM=id=>window.BasculeConsequences.numbers(window.BASCULE_DATA.events[id]||{id});
const TIT_RET=(id,code,n)=>{const r=(window.BASCULE_CORRECTIONS.titulaires_retires||{})[id+'|'+code];return r===undefined?n:(r||'Titulaire non vérifié : rôle seul')};
const NOMS_RET=window.BASCULE_CORRECTIONS.noms_retires||[];const SANS_NOM=s=>NOMS_RET.some(n=>String(s||'').includes(n))?'Titulaire non vérifié : rôle seul':s;
const MENTION=(id,code,n)=>{const C=window.BASCULE_CORRECTIONS,k=id+'|'+code,r=(C.titulaires_retires||{})[k];if(r==='')return 'Nom retiré faute de source officielle datée : rôle seul.';if((C.titulaires_mentions||{})[k])return C.titulaires_mentions[k];return /^(titulaires? non vérifié|non applicable)/i.test(n||'')?'':'Nom relevé au registre le 27 novembre 2026 ; maintien en fonction non vérifié.'};
const RET=(id,code)=>(window.BASCULE_CORRECTIONS.titulaires_retires||{})[id+'|'+code]!==undefined;
const BC=window.BasculeCorrections;const D=window.BASCULE_DATA,C=window.BASCULE_CORRECTIONS,A=window.BASCULE_CONSEQUENCES.evenements;
const O=JSON.parse(fs.readFileSync('exports-v13/observatoire.json','utf8'));
const E=O.evenements, L=O.lectures, DEC=O.decisions_par_chemin;
const byCode={};D.actors.forEach((a,i)=>(byCode[a.code]=byCode[a.code]||[]).push(i));const usedRows=new Set();
function pickActor(a,e){const idx=byCode[a.code]||[];if(!idx.length)return {row:-1,mt:'absent',rows:[],dv:[],alt:[]};
  const P=e.parent||'';let ctx;
  if(P.startsWith('TH-'))ctx=idx.filter(i=>!D.actors[i].pratiques_concernees&&D.actors[i].thematique===P.slice(3).toLowerCase());
  else ctx=idx.filter(i=>(D.actors[i].pratiques_concernees||'').split(',').map(x=>x.trim()).includes(P));
  const tit=[...new Set(idx.map(i=>D.actors[i].titulaire))];
  let row,mt;
  if(ctx.length){const same=ctx.filter(i=>D.actors[i].titulaire===a.titulaire_affiche);row=(same[0]??ctx[0]);mt=ctx.length>1?'contexte (plusieurs lignes)':'contexte'}
  else if(idx.length===1){row=idx[0];mt='seule ligne'}
  else {const same=idx.filter(i=>D.actors[i].titulaire===a.titulaire_affiche);row=same[0]??idx[0];mt='hors contexte'}
  return {row,mt,rows:[row,...idx.filter(i=>i!==row)],dv:tit.length>1?tit:[],alt:idx.filter(i=>i!==row)};
}
const urlOf=s=>{const m=String(s||'').match(/https?:\/\/[^\s;,)»]+/);return m?m[0]:null};
const refIdx={};D.references.forEach(r=>refIdx[r.code]={u:r.url||urlOf(r.source)||urlOf(r.url_source),s:[r.organisme,r.source].filter(Boolean).join(' · ')});
D.published.forEach(p=>refIdx[p.code]={u:p.url||urlOf(p.source),s:[p.auteur_ou_organisme,p.source].filter(Boolean).join(' · ')});
D.proofs.forEach(p=>refIdx[p.preuve]={u:urlOf(p.source),s:p.source});
const fix=(m,id,v)=>(m&&m[id]!=null)?m[id]:v;
// Ajouts des branches complètes du 5 décembre 2026 (clé ajouts_2026_12_05 lue par corrections-finales-lecture.js) : marqués aj (date).
const AJ=id=>BC.ajouts(id);
const ev={};const usedA=new Set();
// Statut de preuve des libellés (relecture Fable, clôture étape 3, 29/11).
const ST={};{const t=fs.readFileSync('../echanges/entrants/cloture-etape3-20261129/consequences-157/LIBELLES-DE-CONSEQUENCES.csv','utf8');
  const rows=[];let cur=[''],q=false,row=[];for(let i=0;i<t.length;i++){const ch=t[i];if(q){if(ch==='"'){if(t[i+1]==='"'){cur[0]+='"';i++}else q=false}else cur[0]+=ch}else if(ch==='"')q=true;else if(ch===';'){row.push(cur[0]);cur=['']}else if(ch==='\n'){row.push(cur[0]);rows.push(row);row=[];cur=['']}else if(ch!=='\r')cur[0]+=ch}
  if(cur[0]||row.length){row.push(cur[0]);rows.push(row)}
  rows.slice(1).forEach(r=>{if(r[1])ST[r[1]]=(r[5]||'').startsWith('hypoth')?'non mesuré':(r[5]||'').startsWith('mesure')?'mesure citée':''})}
// Classement d'affichage proposé par Claude (29/11), à valider : libellés « négatifs » qui énoncent une limite de preuve et non un dommage.
const LIMITES=new Set(['EVP-PD4-A1-N1','EVP-PFC4-A1-N1','EVP-PRR2-A1-N1','EVP-PA1-A1-N1','EVP-PPO3-A1-N1','EVP-PPO2-A1-N1','EVP-PL1-A1-N1','EVP-PAS1-A1-N1','EVT-EDU-A3-N1']);
const MIXTES=new Set(['EVP-PRR3-A1-N1','EVP-PFC4-E1-N1','EVP-PSC1-A1-N1']);
// Liens non reproduits : adresse publique prise pour une clé par le contrôle des secrets du dépôt (arbitrage AR-SCANNER en attente).
const LIEN_RETIRE=u=>/systemic-risk-scenario/.test(u||'');
for(const [id,e] of Object.entries(E)){
  const est=e.estimation_actuelle||{}; const amp=e.ampleur_si_l_evenement_survient||{};
  const au=A[id];
  ev[id]={id,t:fix(C.titres,id,e.titre),d:e.definition.evenement,ech:e.definition.echeance,pop:e.definition.population,ter:e.definition.territoire,crit:e.definition.critere_de_constat,
    etat:BC.rechiffre(id)?.etat||e.etat,rx:(C.reexamen||[]).includes(id)?C.reexamen_texte:'',p:BC.rechiffre(id)?BC.rechiffre(id).centrale:(est.centrale_pct??null),r:BC.rechiffre(id)?BC.rechiffre(id).fourchette:(est.fourchette_de_jugement_pct||null),cf:est.confiance||null,dt:BC.rechiffre(id)?BC.rechiffre(id).date:(est.date||null),
    is:BC.seuils(id,e.estimations_par_seuil||[]).map(x=>({s:x.seuil,p:x.centrale_pct,lo:x.basse_pct,hi:x.haute_pct,cf:x.confiance,pt:x.partition==='oui'})),
    ch:(BC.rechiffre(id)?.sans_choix?[]:e.estimations_selon_un_choix||[]).map(c=>({c:c.choix,p:c.centrale_pct,n:c.note})),
    pour:BC.args(id,'pour',(e.raisonnement||{}).pour),contre:BC.args(id,'contre',(e.raisonnement||{}).contre),up:(e.raisonnement||{}).ferait_monter||[],dn:(e.raisonnement||{}).ferait_baisser||[],
    pos:e.consequences.filter(c=>c.sens.startsWith('pos')).map(c=>({id:c.id,t:c.texte,w:c.population_concernee,st:ST[c.id]||''})).concat(AJ(id).consequences.filter(c=>c.sens==='positive').map(c=>({id:c.id,t:c.texte,w:c.population_concernee,st:c.nature||'',aj:c.date,doc:c.documents}))),neg:e.consequences.filter(c=>c.sens.startsWith('n')&&!LIMITES.has(c.id)).map(c=>({id:c.id,t:c.texte,w:c.population_concernee,mx:MIXTES.has(c.id),st:ST[c.id]||''})).concat(AJ(id).consequences.filter(c=>c.sens!=='positive').map(c=>({id:c.id,t:c.texte,w:c.population_concernee,mx:false,st:c.nature||'',aj:c.date,doc:c.documents}))),
    lim:e.consequences.filter(c=>LIMITES.has(c.id)).map(c=>({id:c.id,t:c.texte,w:c.population_concernee})),
    qui:fix(C.qui,id,amp.qui||null),quand:fix(C.quand,id,amp.quand||null),comment:fix(C.comment,id,amp.comment||null),
    hl:au&&au.grandeur_a_mettre_en_avant?{g:window.BasculeConsequences.get(id).grandeur_a_mettre_en_avant,w:au.avertissement_indispensable||'',q:au.effets_qualitatifs_a_conserver||''}:(C.mesures[id]?{g:C.mesures[id],w:'',q:''}:null),
    gr:NUM(id).map(g=>({g:g.libelle||g.grandeur,v:g.audit_requalified?null:g.valeur,u:g.audit_requalified?'':g.unite,n:g.nature,note:g.note,env:g.environ?1:0})).concat(AJ(id).ampleurs.map(g=>({g:g.grandeur,v:g.valeur,u:g.unite,n:g.nature,note:g.note,env:0,aj:g.date,doc:g.documents}))),
    attr:e.part_attribuable_a_l_ia,inc:fix(C.inconnu,id,e.ce_qui_reste_inconnu),dur:e.duree_des_effets,
    act:(e.acteurs||[]).map(a=>{const m=pickActor(a,e);m.rows.forEach(i=>usedRows.add(i));const x=D.actors[m.row]||{};return {c:a.code,r:a.role,n:TIT_RET(id,a.code,a.titulaire_affiche),l:x.levier_ou_decision_disponible||'',v:a.date_de_verification,row:m.row,mt:m.mt,dv:RET(id,a.code)?[]:[...new Set(m.dv.map(SANS_NOM))],alt:RET(id,a.code)?[]:m.alt,ret:RET(id,a.code)?1:0,vm:MENTION(id,a.code,TIT_RET(id,a.code,a.titulaire_affiche))}}),
    src:BC.refs({id},e.sources).map(s=>{const k=refIdx[s.code]||{};const rr=LIEN_RETIRE(k.u);return {c:s.code,l:s.libelle,o:s.organisme_ou_source,n:s.nature,lim:s.limite,u:rr?null:(k.u||null),ur:rr?1:0}}).concat(AJ(id).sources.map(s=>({c:s.code,l:s.libelle,o:s.organisme_ou_source,n:s.nature,lim:s.limite,u:LIEN_RETIRE(s.url)?null:(s.url||null),ur:LIEN_RETIRE(s.url)?1:0,aj:s.date}))),
    vei:AJ(id).liens.map(l=>({d:l.document,t:l.titre,u:l.url||null,l:l.lien,g:l.grandeur,v:l.valeur,un:l.unite,n:l.nature,te:l.territoire,cp:l.comparabilite,p:l.passage,x:l.explication,aj:l.date})),
    // Contradictions de contradictions.csv rattachées à l'événement (contradictions_evenements.csv, lot I du 5 décembre 2026).
    ctr:(AJ(id).contradictions||[]).map(c=>({c:c.contradiction,h:c.hypothese,f:c.famille_de_veille,po:c.pour,co:c.contre,cp:c.comparabilite,x:c.explication,aj:c.date}))};
}
// chemins
const chem={};const evChem={};
for(const th of L.thematique)for(const c of th.chemins){chem[c.id]={id:c.id,t:c.titre,r:c.resume,th:th.titre,ev:c.evenements};c.evenements.forEach(x=>evChem[x]=evChem[x]||c.id)}
const nat={maintien:'La pratique actuelle se maintient',sans_ia:'Une autre voie, sans IA',retrait:'Retour en arrière après usage de l’IA',assistance:'L’IA assiste, l’humain décide',delegation:'L’IA décide en grande partie'};
const fn=L.activite.map(f=>({id:f.id,t:f.titre,pr:f.pratiques.map(p=>{
  p.chemins.forEach(c=>{chem[c.id]={id:c.id,t:nat[c.nature]||c.nature,nat:c.nature,r:c.resume,th:f.titre+' · '+p.titre,ev:c.evenements};c.evenements.forEach(x=>evChem[x]=evChem[x]||c.id)});
  return {id:p.id,t:p.titre,ch:p.chemins.map(c=>c.id),rep:p.evenements_repris.map(r=>({e:r.evenement,w:r.pourquoi})),sc:p.scenarios_rattaches}})}));
const cq=L.consequences.map(c=>({id:c.id,t:c.titre,ev:c.evenements}));
const dec={};for(const [k,v] of Object.entries(DEC)){dec[k]={it:v.intitule||'',ct:(v.contraintes||'').split(' | ').filter(Boolean),nd:v.nature_de_la_decision||'',qd:(v.qui_decide||'').split(' | ').filter(Boolean),arb:(v.arbitrages||'').split(' | ').filter(Boolean),nr:(v.personnes_affectees_non_representees||'').split(' | ').filter(Boolean)}}

const FI=window.BASCULE_FICHES.fiches;const fiches={};FI.forEach(f=>f.evenements.forEach(e=>{(fiches[e]=fiches[e]||[]).push({c:f.consequence,t:f.texte_pour_le_lecteur,m:f.mecanisme,to:f.touches,a:f.ampleur,n:f.nature_du_chiffre,pa:f.part_ia,rv:f.reversibilite,li:f.limites,in:f.inconnu,b:f.beneficiaires,pe:f.penalises,sb:f.statut_du_benefice||'',sp:f.statut_du_prejudice||'',pj:(f.passages_ajoutes||[]).map(p=>({a:p.affirmation,s:p.source,p:p.passage,f:p.fichier}))})}));
const SCJ=JSON.parse(fs.readFileSync('data/scenarios.json','utf8')).entries;const EVJ=JSON.parse(fs.readFileSync('data/evaluations.json','utf8')).entries;
const scs={};const usedS=new Set(L.activite.flatMap(f=>f.pratiques.flatMap(p=>p.scenarios_rattaches)));
for(const id of usedS){const a=SCJ.find(x=>x.id===id)||{};const b=EVJ.find(x=>x.id===id)||{};scs[id]={id,t:a.title_fr||a.title||b.title||id,sel:b.selection_label||'',nat:b.nature_label||'',pl:b.plausibility||'',m:b.mechanism_and_conditions||'',o:b.objection_or_limit||'',sig:b.proposed_signal||'',cd:b.consequences_and_decision||'',hz:(a.horizon||{}).as_stated||'',src:(a.primary_sources||[]).map(x=>({u:x.url,t:[x.author,x.title,x.date].filter(Boolean).join(' · ')}))}}
const act={};for(const i of usedRows){const x=D.actors[i];act[i]={lot:x.lot,th:x.thematique,pc:x.pratiques_concernees||'',r:x.role,i:x.institution,n:SANS_NOM(x.titulaire),dep:x.titulaire_depuis,u:urlOf(x.url_source_du_nom),comp:x.competence_formelle,lev:x.levier_ou_decision_disponible,pr:x.pouvoir_reel_et_contraintes,mo:x.moyens,ac:x.actes_documentes,pos:x.position_publique_datee,ne:x.ce_qui_n_est_pas_etabli,v:x.date_de_verification}}
const out={fiches,scs,act,meta:{date:O.meta.date,base:O.meta.base,n:Object.keys(ev).length,perimetre:'216 événements de référence ; hors 4 propositions transparence',retires:Object.values(ev).reduce((a,e)=>a+e.src.filter(x=>x.ur).length,0)},ev,chem,evChem,fn,cq,dec};
fs.writeFileSync(process.argv[2],JSON.stringify(out));console.log('ok',fs.statSync(process.argv[2]).size, Object.values(ev).filter(e=>e.hl).length, Object.values(ev).filter(e=>!evChem[e.id]).length, Object.values(ev).reduce((a,e)=>a+e.src.filter(s=>s.u).length,0), Object.values(ev).reduce((a,e)=>a+e.src.length,0));
