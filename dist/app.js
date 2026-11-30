
if(new URLSearchParams(location.search).get('lang')==='en' && location.pathname==='/') location.replace('/en.html'+location.hash);
const cards=[...document.querySelectorAll('.function-card')], buttons=[...document.querySelectorAll('[data-target]')];
const search=document.querySelector('#search'), result=document.querySelector('#search-result');
const norm=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
function select(id){if(!buttons.length)return;cards.forEach(c=>c.hidden=c.id!==id);buttons.forEach(b=>{b.classList.toggle('active',b.dataset.target===id);b.setAttribute('aria-pressed',String(b.dataset.target===id));});}
buttons.forEach(b=>b.addEventListener('click',()=>{if(search)search.value='';if(result)result.textContent='';select(b.dataset.target);history.replaceState(null,'','#'+b.dataset.target);}));
function reveal(){const id=decodeURIComponent(location.hash.slice(1));const node=document.getElementById(id);if(!node)return;const library=node.querySelector(':scope > details.reading-library');if(library)library.open=true;const card=node.closest('.function-card');if(card){if(search)search.value='';select(card.id);}for(let p=node;p;p=p.parentElement)if(p.tagName==='DETAILS')p.open=true;node.scrollIntoView({block:'start'});}
if(buttons.length)select(buttons[0].dataset.target);
search?.addEventListener('input',()=>{const q=norm(search.value.trim());if(!q){select(buttons[0].dataset.target);result.textContent='';return;}buttons.forEach(b=>{b.classList.remove('active');b.setAttribute('aria-pressed','false');});let n=0;cards.forEach(c=>{c.hidden=!norm(c.textContent).includes(q);if(!c.hidden)n++;c.querySelectorAll('.rung').forEach(r=>r.open=norm(r.textContent).includes(q));});result.textContent=n+(document.documentElement.lang==='en'?' matching functions':' fonctions correspondantes');});
const scenarioList=document.querySelector('#scenario-list'), scenarioSearch=document.querySelector('#scenario-search');
let scenarioLimit=12;
if(scenarioList){const more=document.createElement('button');more.type='button';more.className='secondary';scenarioList.after(more);function filterScenarios(){const q=norm(scenarioSearch.value);let n=0;scenarioList.querySelectorAll('.scenario').forEach(c=>{const match=norm(c.textContent).includes(q);c.hidden=!match||n>=scenarioLimit;if(match)n++;});more.hidden=n<=scenarioLimit;more.textContent=document.documentElement.lang==='en'?'Show more scenarios ('+Math.max(0,n-scenarioLimit)+')':'Afficher d’autres scénarios ('+Math.max(0,n-scenarioLimit)+')';}more.addEventListener('click',()=>{scenarioLimit+=24;filterScenarios();});scenarioSearch.addEventListener('input',()=>{scenarioLimit=12;filterScenarios();});const revealScenario=()=>{if(location.hash.startsWith('#sc-')){scenarioLimit=Infinity;scenarioSearch.value='';filterScenarios();reveal();}};window.addEventListener('hashchange',revealScenario);filterScenarios();revealScenario();}
window.addEventListener('hashchange',reveal);document.addEventListener('click',e=>{const a=e.target.closest('a');if(a&&a.hash&&a.pathname===location.pathname&&a.hash===location.hash)setTimeout(reveal,0);});if(location.hash)setTimeout(reveal,50);

document.querySelectorAll('.assessment-scope').forEach(scope=>{
 const buttons=[...scope.querySelectorAll('[data-assessment-filter]')],cards=[...scope.querySelectorAll('[data-assessment]')];
 const search=scope.querySelector('[data-assessment-search]'),count=scope.querySelector('[data-assessment-count]');
 let selected='D';
 const normalize=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
 function update(){let n=0;const q=normalize(search?.value||'');cards.forEach(card=>{const match=(selected==='all'||card.dataset.assessment===selected)&&normalize(card.textContent).includes(q);card.hidden=!match;if(match)n++;});buttons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.assessmentFilter===selected)));if(count)count.textContent=n+' / '+cards.length+(document.documentElement.lang==='en'?' dossiers displayed':' dossiers affichés');}
 buttons.forEach(b=>b.addEventListener('click',()=>{selected=b.dataset.assessmentFilter;update();}));search?.addEventListener('input',update);update();
});

document.querySelectorAll('.decision-export').forEach(button=>button.addEventListener('click',()=>{
 const sheet=button.closest('.decision-sheet');
 const body=[sheet.dataset.title,location.href,...Array.from(sheet.querySelectorAll('label')).map(label=>label.firstChild.textContent+'\n'+label.querySelector('textarea').value)].join('\n\n');
 const url=URL.createObjectURL(new Blob([body],{type:'text/plain;charset=utf-8'}));
 const link=document.createElement('a');link.href=url;link.download='bascule-ia-decision.txt';document.body.appendChild(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
 sheet.querySelector('.export-status').textContent=document.documentElement.lang==='en'?'Export requested.':'Export demandé.';
}));
