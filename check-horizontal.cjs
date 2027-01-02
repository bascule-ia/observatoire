'use strict';
// Régressions réelles de la migration : identifiants, issues, attribution et accès au corpus.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const raw=JSON.parse(fs.readFileSync('dist/exports-v13/observatoire.json','utf8'));
const data=JSON.parse(fs.readFileSync('dist/explorateur-horizontal-data.json','utf8'));
assert.deepEqual(Object.keys(data.ev).sort(),Object.keys(raw.evenements).sort());
// Estimations réexaminées et seuils corrigés (décisions de Clément du 4 décembre 2026) : seule la couche de corrections change le chiffre.
const CF0=(()=>{const s=fs.readFileSync('dist/corrections-finales-data.js','utf8');return JSON.parse(s.slice(s.indexOf('{'),s.lastIndexOf('}')+1));})();
// Le rechiffrage du 5 décembre 2026 (branches complètes, signal atteint) prime sur celui du 4 décembre.
const RC=id=>CF0.rechiffrage_2027_01_02?.[id]?CF0.rechiffrage_2027_01_02[id]:CF0.rechiffrage_2026_12_26?.[id]?CF0.rechiffrage_2026_12_26[id]:CF0.rechiffrage_2026_12_25?.[id]?CF0.rechiffrage_2026_12_25[id]:CF0.rechiffrage_2026_12_23?.[id]?CF0.rechiffrage_2026_12_23[id]:CF0.rechiffrage_2026_12_05?.[id]?.fourchette?CF0.rechiffrage_2026_12_05[id]:CF0.rechiffrage?.[id]?.fourchette?CF0.rechiffrage[id]:null,SR=(id,s)=>CF0.seuils_rechiffres?.[id]?.[s.seuil],SL=(id,s)=>CF0.seuils_libelles?.[id]?.[s.seuil]||s.seuil;
let issues=0;
for(const [id,e]of Object.entries(raw.evenements)){
  const actual=data.ev[id];assert.equal(actual.p,RC(id)?RC(id).centrale:(e.estimation_actuelle?.centrale_pct??null),id);if(RC(id))assert.deepEqual(actual.r,RC(id).fourchette,id);
  const expected=e.estimations_par_seuil||[];assert.equal(actual.is.length,expected.length,id);
  expected.forEach((s,i)=>{const v=SR(id,s)||[s.centrale_pct,s.basse_pct,s.haute_pct];assert.equal(actual.is[i].s,SL(id,s),id);assert.equal(actual.is[i].p,v[0],id);assert.equal(actual.is[i].lo,v[1],id);assert.equal(actual.is[i].hi,v[2],id);issues++;});
}
assert.equal(issues,42);
const ctx={window:{}};vm.runInNewContext(fs.readFileSync('dist/fiches-consolidees-data.js','utf8'),ctx);
for(const f of ctx.window.BASCULE_FICHES.fiches)for(const id of f.evenements){
  const actual=data.fiches[id].find(x=>x.c===f.consequence&&x.t===f.texte_pour_le_lecteur);assert(actual,id);
  assert.equal(typeof actual.pa,'string',id+': attribution remplacée par les passages');
  assert.equal(actual.pa,f.part_ia,id);assert.equal(actual.sb,f.statut_du_benefice||'',id);assert.equal(actual.sp,f.statut_du_prejudice||'',id);
  assert.deepEqual(actual.pj,JSON.parse(JSON.stringify((f.passages_ajoutes||[]).map(p=>({a:p.affirmation,s:p.source,p:p.passage,f:p.fichier})))),id);
}
const practices=data.fn.flatMap(f=>f.pr),paths=practices.flatMap(p=>p.ch);
assert.equal(data.fn.length,12);assert.equal(practices.length,43);assert.equal(paths.length,181);
assert.equal(new Set(data.cq.flatMap(g=>g.ev)).size,216,'Couverture des liens directs par conséquence');
assert.deepEqual(practices.map(p=>p.id).sort(),raw.lectures.activite.flatMap(f=>f.pratiques.map(p=>p.id)).sort());
const html=fs.readFileSync('dist/arbre.html','utf8');
for(const match of html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g))if(match[1].trim())new vm.Script(match[1]);
assert(/src="explorateur-horizontal-data\.js\?v=\d{8}[a-z]?"/.test(html),'données de l’accueil sans numéro de version');
assert(html.includes('Transparence et pouvoir d’analyse'));assert(!html.includes('Variante proposée par Claude'));
for(const p of ['exploration-detaillee.html','parcours.html','demarche.html','bibliotheque.html','qui-je-suis.html','consequences-documentees.html'])assert(fs.existsSync('dist/'+p),p);
const legacy=fs.readFileSync('dist/exploration-detaillee.html','utf8');assert(legacy.includes('id="view-extension"'));assert(legacy.includes('id="bascule-legacy-route"'));
// Accueil et page détaillée lisent la même couche de corrections : aucune valeur masquée, « environ » et titulaires réduits au rôle.
const cx={window:{}};vm.runInNewContext(fs.readFileSync('dist/corrections-finales-data.js','utf8'),cx);const CF=cx.window.BASCULE_CORRECTIONS;
const grs=id=>JSON.stringify(data.ev[id].gr);
assert(!/rapportés à l’ensemble/.test(grs('EVT-EMP-B3')),'B3 : valeur masquée réapparue');
assert(!data.ev['EVT-EMP-A8'].gr.some(g=>Math.round(g.v)===1990),'A8 : 1 990 réapparu');
assert(!/hypothèse basse/.test(grs('EVT-EMP-A1')),'A1 : libellé masqué réapparu');
assert(data.ev['EVT-EMP-A5'].gr.some(g=>g.env===1),'A5 : « environ » absent');
assert.equal(data.ev['EVT-EMP-A5'].hl.g,CF.mesures['EVT-EMP-A5'],'A5 : mesure corrigée absente');
let ret=0;for(const [k,v] of Object.entries(CF.titulaires_retires)){const [id,code]=k.split('|');const a=data.ev[id].act.find(x=>x.c===code);assert(a,k);assert.equal(a.n,v||'Titulaire non vérifié : rôle seul',k);assert.equal(a.ret,1,k);assert.deepEqual([a.dv,a.alt],[[],[]],k);ret++;}
assert.equal(ret,73);
{const f=k=>{const [id,c]=k.split('|');return data.ev[id].act.find(x=>x.c===c)};assert(!JSON.stringify(f('EVT-AUT-A1|ACT-LAB-OPENAI')).includes('Sam Altman'));assert(!JSON.stringify(f('EVT-POU-D1|ACT-MIN-MEAE')).includes('Chappaz'));assert(/source officielle du 17 novembre 2026/.test(f('EVT-EMP-T1|ACT-MIN-ECO').vm),'mention datée absente');assert.equal(f('EVT-EMP-A1|ACT-DGEFP').vm,'Nom retiré faute de source officielle datée : rôle seul.');}
// Décision de Clément du 29/11 : réserve « estimation en réexamen » sur 45 estimations, chiffres inchangés.
{const rx=Object.values(data.ev).filter(e=>e.rx);assert.equal(rx.length,0);assert.equal(Object.values(CF0.rechiffrage).filter(x=>x.fourchette).length,36);const P5=(id,v)=>CF0.rechiffrage_2026_12_23?.[id]?.centrale??(CF0.rechiffrage_2026_12_05?.[id]?.fourchette?CF0.rechiffrage_2026_12_05[id].centrale:v);assert.equal(data.ev['EVT-SAN-B1'].p,P5('EVT-SAN-B1',60));assert.equal(data.ev['EVT-RES-A3'].p,P5('EVT-RES-A3',15));assert.equal(data.ev['EVT-POU-A1'].p,P5('EVT-POU-A1',55));}
// Faits affichés corrigés sur pièces (Opus pro A1/A4, 29/11), probabilités inchangées.
{const e=id=>data.ev[id];assert(!e('EVT-FIN-C2').contre.includes('Évolution antérieure non relevée ici.'));assert(e('EVT-EMP-A5').pour.some(x=>x.includes('comme l’IA')));const s=e('EVT-EDU-C2').src.find(x=>x.c==='REF-V-EDU-ASSIST-20M');assert.equal(s.n,'annonce');assert(!/Académie de Bordeaux$/.test(s.o));assert(!e('EVT-EMP-B2').src.find(x=>x.c==='REF-V-4J-PART').l.includes('Dares'));}
// Ajouts des branches complètes du 5 décembre 2026 : chaque ajout de la couche de corrections est affiché, une ligne d’export par lien.
{const AJ=CF0.ajouts_2026_12_05||{};let n=0;for(const [id,l] of Object.entries(AJ.liens||{})){assert.deepEqual(data.ev[id].vei.map(x=>x.d),l.map(x=>x.document),id);n+=l.length;}
 assert.equal(Object.values(data.ev).reduce((a,e)=>a+(e.vei||[]).length,0),n);
 const de=fs.existsSync('dist/exports-v13/documents_evenements.csv')?fs.readFileSync('dist/exports-v13/documents_evenements.csv','utf8').split(/\r?\n/).filter(x=>/;2026-12-05$/.test(x)).length:0;assert.equal(de,n,'documents_evenements.csv');
 {let m=0;for(const [id,l] of Object.entries(AJ.contradictions||{})){assert.deepEqual(data.ev[id].ctr.map(x=>x.c),l.map(x=>x.contradiction),id);m+=l.length;}
  assert.equal(Object.values(data.ev).reduce((a,e)=>a+(e.ctr||[]).length,0),m);
  const ce=fs.existsSync('dist/exports-v13/contradictions_evenements.csv')?fs.readFileSync('dist/exports-v13/contradictions_evenements.csv','utf8').split(/\r?\n/).filter(x=>/;2026-12-05$/.test(x)).length:0;assert.equal(ce,m,'contradictions_evenements.csv');}
 for(const [id,l] of Object.entries(AJ.sources||{}))for(const s of l)assert(data.ev[id].src.some(x=>x.c===s.code&&x.aj),id+' '+s.code);
 for(const [id,l] of Object.entries(AJ.consequences||{}))for(const c of l)assert(data.ev[id][c.sens==='positive'?'pos':'neg'].some(x=>x.id===c.id&&x.t===c.texte),c.id);
 for(const [id,l] of Object.entries(AJ.ampleurs||{}))for(const g of l)assert(data.ev[id].gr.some(x=>x.g===g.grandeur&&x.v===g.valeur&&x.aj),id+' '+g.grandeur);
 for(const [id,r] of Object.entries(CF0.rechiffrage_2026_12_05||{}))if(r.fourchette)assert.equal(data.ev[id].dt,r.date,id);}
const vu=JSON.stringify(data);for(const n of CF.noms_retires)assert(!vu.includes(n),'nom retiré encore présent sur l’accueil : '+n);assert.equal(CF.noms_retires.length,14);
assert(html.includes('Personnes affectées dont la participation à la décision n’est pas établie')&&!html.includes('sans représentant'));
console.log('Conforme : 216 événements et probabilités, 42 issues, 39 fiches avec attribution et passages distincts, 12 fonctions, 43 pratiques, 181 chemins et accès aux contenus complets.');
