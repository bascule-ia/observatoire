"""Installe la présentation Opus retenue, avec accès conservé au corpus complet.
À lancer après construire-donnees.cjs. Aucun événement ou jugement réécrit.
"""
import pathlib
import runpy

ROOT=pathlib.Path(__file__).resolve().parents[2]
VAR=ROOT/'variantes/claude-2026-11-29'
DIST=ROOT/'dist'

API=r'''
  window.BasculeHorizontal={
    data:D,
    selection:()=>({...S}),
    activite:(fn,pr)=>{S.mode='act';S.fn=fn;S.pr=pr||null;S.ch=null;S.ev=null;renderPicker();render()},
    consequence:id=>{S.mode='cq';S.cq=id;S.ch=null;S.ev=null;renderPicker();render()},
    evenement:id=>{
      if(!D.ev[id])return false;
      S.mode='cq';S.cq=(D.cq.find(g=>g.ev.includes(id))||D.cq[0]).id;
      S.ch=null;S.ev=id;
      const v=chemins();S.ch=(v.list.find(c=>c.ev.includes(id))||v.list[0]).id;
      renderPicker();render();openDrawer('ev:'+id);return true;
    },
    fermer:closeDrawer
  };
  function suivreAdresse(){
  const h=decodeURIComponent(location.hash.slice(1));
  if(h==='extension'||/^EVT-TR-/.test(h))location.replace('exploration-detaillee.html#'+encodeURIComponent(h));
  else if(D.ev[h])window.BasculeHorizontal.evenement(h);
  else if(h==='consequences')window.BasculeHorizontal.consequence('CQ-EMPLOI');
  else if(h==='activites')window.BasculeHorizontal.activite(S.fn,S.pr);
  else if(h&&h!=='top'){
    const g=D.cq.find(g=>g.id.toLowerCase()==='cq-'+h.toLowerCase());
    if(g)window.BasculeHorizontal.consequence(g.id);
    else location.replace('exploration-detaillee.html#'+encodeURIComponent(h));
  }
  }
  window.addEventListener('hashchange',suivreAdresse);
  suivreAdresse();
'''

def write(path,text):path.write_bytes(text.encode('utf-8'))

if __name__=='__main__':
    source=(VAR/'index.html').read_text(encoding='utf-8')
    # Le texte d'attribution reste pa ; les passages ajoutés ont une clé propre.
    source=source.replace('f.pa&&f.pa.length','f.pj&&f.pj.length').replace('pl(f.pa.length,','pl(f.pj.length,').replace('f.pa.map(x=>','f.pj.map(x=>')
    write(VAR/'index.html',source)
    complete=DIST/'exploration-detaillee.html'
    if not complete.exists():
        previous=(DIST/'index.html').read_bytes()
        assert b'BasculeAtlas' in (DIST/'atlas.js').read_bytes()
        assert b'id="function-select"' in previous
        complete.write_bytes(previous)
    legacy=complete.read_text(encoding='utf-8')
    if 'id="bascule-legacy-route"' not in legacy:
        router='''<script id="bascule-legacy-route">(()=>{function route(){const a=window.BasculeAtlas;if(!a)return;const h=decodeURIComponent(location.hash.slice(1));if(h==='extension')a.setView('extension');else if(/^EVT-TR-/.test(h)){a.setView('extension');a.eventDetails(h)}}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',route,{once:true});else route();window.addEventListener('hashchange',route)})();</script>'''
        write(complete,legacy.replace('</body>',router+'\n</body>'))
    html=source.replace('Bascule IA · variante Claude','Bascule IA · Explorer les possibles')
    html=html.replace('src="donnees.js"','src="explorateur-horizontal-data.js?v=20261205b"').replace("fetch('donnees.json')","fetch('explorateur-horizontal-data.json')")
    html=html.replace('https://bascule-ia-demo.kzi33.chatgpt.site/','')
    for page in ('parcours.html','demarche.html','bibliotheque.html','qui-je-suis.html'):
        html=html.replace('href="'+page+'" target="_blank" rel="noopener"','href="'+page+'"')
    html=html.replace('<span class="side">Variante · données V13 du 27 novembre 2026</span>','<a class="side" href="exploration-detaillee.html">Tous les contenus</a>')
    html=html.replace('Elles portent chacune sur un des <b id="nev">216</b> événements datés ;','Chaque probabilité porte sur un événement daté ;<b id="nev" hidden></b>')
    html=html.replace('<p>Variante de comparaison : elle couvre les 216 événements de référence, sans les quatre propositions sur la transparence ni les autres pages du site.</p>','<p><a href="exploration-detaillee.html#extension">Transparence et pouvoir d’analyse</a> · <a href="consequences-documentees.html">Conséquences documentées</a></p>')
    start=html.index('<footer class="foot">'); end=html.index('</footer>',start)
    html=html[:start]+'''<footer class="foot">Les sources, dates et limites sont accessibles dans les fiches. <a href="exploration-detaillee.html">Explorer toutes les données</a> · <a href="demarche.html">La démarche</a> · <a href="bibliotheque.html">Bibliothèque</a>.</footer>'''+html[end+len('</footer>'):]
    marker='  renderPicker();render();\n}).catch('
    assert marker in html
    html=html.replace(marker,'  renderPicker();render();\n'+API+'\n}).catch(',1)
    write(DIST/'index.html',html)
    data=(VAR/'donnees.json').read_text(encoding='utf-8')
    write(VAR/'donnees.js','window.BASCULE_VARIANTE='+data+';\n')
    write(DIST/'explorateur-horizontal-data.json',data)
    write(DIST/'explorateur-horizontal-data.js','window.BASCULE_VARIANTE='+data+';\n')
    # Le contrôle de l'ancien moteur vise sa page conservée, et non le nouveau moteur.
    check=ROOT/'check-v13.cjs'
    text=check.read_text(encoding='utf-8').replace("fs.readFileSync('dist/index.html','utf8')","fs.readFileSync('dist/exploration-detaillee.html','utf8')")
    write(check,text)
    for name in ('controler_parcours.cjs','exporter_rendu.cjs'):
        p=ROOT/'echanges/outils'/name
        text=p.read_text(encoding='utf-8').replace('http://localhost:8765/index.html','http://localhost:8765/exploration-detaillee.html')
        write(p,text)
    runpy.run_path(str(ROOT/'echanges/outils/harmoniser_rubriques.py'),run_name='__main__')
    runpy.run_path(str(ROOT/'echanges/outils/nettoyer_restitution.py'),run_name='__main__')
    runpy.run_path(str(ROOT/'echanges/outils/installer_reperes_publics.py'),run_name='__main__')
    print('Présentation Opus installée ; exploration détaillée, propositions et pages existantes conservées.')
