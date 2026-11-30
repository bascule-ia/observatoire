/* Export de préparation exécutant le code d'affichage. Ce n'est PAS un contrôle navigateur. */
const fs=require('fs'),path=require('path'),vm=require('vm'),crypto=require('crypto'),assert=require('assert/strict');
const root=path.resolve(__dirname,'../../..'),dist=path.join(root,'dist');
const out=process.argv[2];if(!out)throw new Error('Chemin de sortie requis');
const nodes=new Map();
function node(id){if(!nodes.has(id))nodes.set(id,{id,innerHTML:'',textContent:'',value:'',dataset:{},listeners:{},scrollLeft:0,scrollWidth:1500,clientWidth:1000,addEventListener(k,f){this.listeners[k]=f},setAttribute(){},querySelectorAll(){return[]},querySelector(){return null},replaceChildren(){},getBoundingClientRect(){return{left:0,right:100,top:0,height:100,width:100}},showModal(){this.open=true},close(){this.open=false},scrollTo(){},scrollBy(){}});return nodes.get(id);}
const ctx={window:{addEventListener(){}},document:{getElementById:node,querySelectorAll(){return[]},addEventListener(){},activeElement:null},location:{hash:'#consequences',href:'http://localhost/#consequences'},history:{replaceState(){}},requestAnimationFrame(){},URL,Intl,console,setTimeout};
const files=['atlas-v13-data.js','consequences-audit-data.js','corrections-finales-data.js','corrections-finales-lecture.js','consequences-lecture.js','atlas.js'];
for(const f of files)vm.runInNewContext(fs.readFileSync(path.join(dist,f),'utf8'),ctx,{filename:f});
const A=ctx.window.BasculeAtlas,D=ctx.window.BASCULE_DATA;
const raw=JSON.parse(fs.readFileSync(path.join(dist,'exports-v13/observatoire.json'),'utf8'));
const before=JSON.stringify(raw);
const events=[];
for(const [id,item] of A.eventMap){
  A.eventDetails(id);
  const e=item.e;
  events.push({id,extension:!!e.extension,etat:e.etat,active:!!e.prevision_active,titre_calcule:node('dialog-title').textContent,html_detail:node('dialog-body').innerHTML});
}
const views=[];
function snapshot(kind,id,fn,pr){
  if(!/Réduire/.test(node('all-events').textContent))node('all-events').listeners.click();
  const expected=A.visibleItems().map(x=>x.e.id);
  const cards=[...node('branches').innerHTML.matchAll(/class="prob-card" data-open="([^"]+)"/g)].map(m=>m[1]);
  const expectedSet=[...new Set(expected)].sort(),cardSet=[...new Set(cards)].sort();
  views.push({type:kind,id,fonction:fn||null,pratique:pr||null,evenements_attendus:expectedSet,evenements_dans_html:cardSet,occurrences_selection:expected.length,occurrences_html:cards.length,reprises_visuelles:cards.length-cardSet.length,coherent:JSON.stringify(expectedSet)===JSON.stringify(cardSet)});
}
A.setView('paths');
for(const t of D.thematiques){A.setTheme(t.id);snapshot('thematique',t.id);}
A.setView('activity');
for(const f of D.activity){node('function-select').listeners.change({target:{value:f.id}});snapshot('fonction',f.id,f.id);}
for(const f of D.activity){node('function-select').listeners.change({target:{value:f.id}});for(const p of f.pratiques){node('practice-select').listeners.change({target:{value:p.id}});snapshot('pratique',p.id,f.id,p.id);}}
A.setView('extension');snapshot('extension','transparence');
assert.equal(events.filter(e=>!e.extension).length,216);
assert.equal(events.filter(e=>e.extension).length,4);
assert.equal(JSON.stringify(raw),before);
for(const [id,reference] of Object.entries(raw.evenements)){
  assert.deepEqual(JSON.parse(JSON.stringify(A.eventMap.get(id).e.raw)),reference,'Référence modifiée : '+id);
}
assert(views.every(v=>v.coherent),'Écart entre sélection et cartes HTML, après distinction des reprises visuelles');
const sources=Object.fromEntries(files.map(f=>[f,crypto.createHash('sha256').update(fs.readFileSync(path.join(dist,f))).digest('hex')]));
fs.writeFileSync(out,JSON.stringify({nature:'HTML calcule par les fonctions de presentation dans un DOM simule, pas un rendu navigateur',sources,events,views},null,2));
console.log(events.length+' fiches calculées, '+views.length+' vues contrôlées ; aucune mutation du référentiel. Aucun contrôle graphique ni nouveau contrôle du sens.');
