'use strict';
// Vérification déterministe du contenu généré et de sa lecture, sans navigateur.
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const root=path.resolve(__dirname,'../..'),context={window:{}};vm.createContext(context);
for(const name of ['fiches-consolidees-data.js','fiches-consolidees-lecture.js'])vm.runInContext(fs.readFileSync(path.join(root,'dist',name),'utf8'),context);
const source=JSON.parse(fs.readFileSync(path.join(root,'echanges/entrants/cloture-etape1-20261129/fiches/FICHES-CONSOLIDEES-2.json'),'utf8'));
const generated=context.window.BASCULE_FICHES.fiches;
assert.equal(generated.length,39);
for(const f of generated){
  const original=source.find(x=>x.id===f.id);assert(original);
  for(const key of ['beneficiaires','penalises','statut_du_benefice','statut_du_prejudice'])assert.equal(f[key],original[key],`${f.id}: ${key}`);
  const html=context.window.BasculeFiches.detail(f.evenements[0]);
  assert(html.includes('Bénéficiaires possibles'));assert(html.includes('Personnes pénalisées'));
  assert(!html.includes('undefined'));assert(!html.includes('[object Object]'));
}
assert.equal(generated.reduce((n,f)=>n+f.passages_ajoutes.length,0),4);
const solitude=generated.find(f=>f.id==='TH-LIENS-C1');
assert(solitude.mecanisme.includes('sans groupe privé d’assistant')||solitude.mecanisme.includes("sans groupe privé d'assistant"));
assert(!JSON.stringify(solitude).includes('n’a pas été comparée à la version 1'));
assert.equal(generated.find(f=>f.id==='TH-POPULATION-C2').mecanisme,source.find(f=>f.id==='TH-POPULATION-C2').mecanisme);
assert(Array.isArray(generated.find(f=>f.id==='TH-POPULATION-C1').passages.ecarts));
console.log('Conforme : 39 fiches, bénéfices et préjudices fidèles, quatre ajouts, portée solitude et écart par âge ; lecture simulée, pas de contrôle graphique.');
