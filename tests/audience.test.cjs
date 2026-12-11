const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const {execFileSync} = require('node:child_process');
const vm = require('node:vm');
test('build, endpoint privé en lecture, et validation des dimensions', async () => {
  execFileSync(process.execPath,['echanges/outils/preparer-audience.cjs']);
  for (const f of ['index.html','en.html','confidentialite.html']) {
    assert.equal(fs.readFileSync('dist/'+f,'utf8').match(/src="\/audience-bascule\.js"/g).length,1);
  }
  const {dimension,onRequest} = await import('../functions/api/audience.js');
  const data = await import('../functions/audience-dimensions.mjs');
  const ev = {e:'page',p:'/index.html',d:'',n:0,lang:'fr'};
  assert.equal(dimension(ev).p,'/');
  assert.equal(dimension({...ev,p:'/?email=personne@example.com'}),null);
  assert.equal(dimension({...ev,e:'recherche_metier',d:'personne@example.com'}),null);
  assert.ok(dimension({...ev,e:'recherche_metier',d:data.jobs[0]}));
  assert.equal(dimension({...ev,e:'temps_visible',n:601}),null);
  assert.ok(dimension({...ev,e:'temps_visible',n:30}));
  const url = 'https://bascule-ia.org/api/audience';
  const req = (obj,headers={}) => new Request(url,{method:'POST',body:JSON.stringify(obj),headers:{origin:'https://bascule-ia.org','content-type':'application/json',...headers}});
  let writes = [];
  const env = {BASCULE_AUDIENCE:{prepare(q){assert.match(q,/ON CONFLICT/);return {bind(...args){writes.push(args);return {run:async()=>{}}}}}}};
  assert.equal((await onRequest({request:new Request(url),env})).status,405);
  assert.equal((await onRequest({request:req(ev,{origin:'https://example.net'}),env})).status,403);
  assert.equal((await onRequest({request:req(ev,{'sec-gpc':'1'}),env})).status,204);
  assert.equal((await onRequest({request:req({...ev,d:'private@example.com'}),env})).status,400);
  assert.equal(writes.length,0);
  assert.equal((await onRequest({request:req(ev),env:{}})).status,503);
  assert.equal((await onRequest({request:req(ev),env})).status,204);
  assert.deepEqual(writes[0].slice(1),['fr','/','page','',0]);
});
test('le navigateur envoie un résultat sans texte libre et respecte le refus', () => {
  const script=fs.readFileSync('dist/audience-bascule.js','utf8');
  function fixture(refuse=false) {
    const data=[], events={}, timers=[];
    const field={id:'cherche-m',value:'personne@example.com',isConnected:true};
    const doc={documentElement:{lang:'fr'},visibilityState:'visible',hidden:false,
      addEventListener:(e,f)=>events[e]=f,querySelector:s=>s==='#res-m'?{textContent:'Aucun métier trouvé',querySelectorAll:()=>[]}:null};
    vm.runInNewContext(script,{document:doc,navigator:{},location:{hostname:'bascule-ia.org',pathname:'/'},window:{addEventListener:(e,f)=>events[e]=f},
      localStorage:{getItem:()=>refuse?'1':null},performance:{now:()=>1},fetch:(u,o)=>{data.push(JSON.parse(o.body));return Promise.resolve();},
      clearTimeout(){},setTimeout:f=>timers.push(f)});
    events.input({target:field});timers[0]();
    return data;
  }
  assert.deepEqual(fixture().map(x=>[x.e,x.d]),[['page',''],['recherche','sans_resultat']]);
  assert.deepEqual(fixture(true),[]);
});
