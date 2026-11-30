'use strict';
// Fiches de conséquences consolidées (lot Fable du 29 novembre 2026), affichées dans le détail des événements reliés.
(()=>{
const F=window.BASCULE_FICHES;if(!F)return;
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const NATURE={'causalité étayée':'Causalité étayée','association observée':'Association observée, pas une causalité','condition':'Condition','mécanisme théorique':'Mécanisme théorique, non mesuré','hypothèse':'Hypothèse'};
const byEvent={};for(const f of F.fiches)for(const id of f.evenements||[])(byEvent[id]=byEvent[id]||[]).push(f);
function fiche(f){
  const liens=f.liens.length?'<h4>Comment : maillons et nature de chaque lien</h4><ol class="fiche-liens">'+f.liens.map(l=>'<li>'+esc(l.de)+' → '+esc(l.vers)+' <span class="source-type">'+esc(NATURE[l.nature]||l.nature)+'</span>'+(l.remarque?'<br><span class="fine">'+esc(l.remarque)+'</span>':'')+'</li>').join('')+'</ol>':'';
  const acteurs=f.acteurs.length?'<h4>Acteurs et leviers</h4><p class="fine">Ces rôles indiquent une capacité d’action. Ils ne prouvent ni soutien au scénario ni faute personnelle.</p><ul>'+f.acteurs.map(a=>'<li>'+(a.designation?esc(a.designation)+' : ':'')+esc(a.role)+' · '+esc(a.pouvoir)+(a.remarque?'<br><span class="fine">'+'Limite : '+esc(a.remarque)+'</span>':'')+'</li>').join('')+'</ul>':'';
  const limites=[f.limites,...(f.precisions||[]),f.independance_des_sources].filter(Boolean);
  const p=f.passages;
  return '<div class="detail-block fiche-consolidee" data-fiche="'+esc(f.id)+'"><p><strong>'+esc(f.consequence)+'</strong></p>'+(f.texte_pour_le_lecteur?'<p>'+esc(f.texte_pour_le_lecteur)+'</p>':'')+
  '<p><strong>Qui est touché :</strong> '+esc(f.touches)+'</p><p><strong>Ampleur :</strong> '+esc(f.ampleur)+' <span class="source-type">'+esc(f.nature_du_chiffre)+'</span></p><p><strong>Part attribuable à l’IA :</strong> '+esc(f.part_ia)+'</p>'+
  '<p><strong>Échéance de l’événement :</strong> '+esc(f.horizon_evenement)+'</p><p><strong>Début des effets :</strong> '+esc(f.debut_des_effets)+' · <strong>Durée :</strong> '+esc(f.duree_des_effets)+' · <strong>Réversibilité :</strong> '+esc(f.reversibilite)+'</p>'+
  '<p><strong>Bénéficiaires possibles :</strong> '+esc(f.beneficiaires)+' <span class="source-type">'+esc(f.statut_du_benefice)+'</span></p><p><strong>Personnes pénalisées :</strong> '+esc(f.penalises)+' <span class="source-type">'+esc(f.statut_du_prejudice)+'</span></p>'+
  liens+acteurs+'<h4>Limites et inconnues</h4><ul>'+limites.map(x=>'<li>'+esc(x)+'</li>').join('')+(f.inconnu?'<li>Inconnu : '+esc(f.inconnu)+'</li>':'')+(f.lacunes||[]).map(x=>'<li>Lacune : '+esc(x)+'</li>').join('')+'</ul>'+
  ((f.passages_ajoutes||[]).length?'<details><summary>Passages complémentaires</summary>'+f.passages_ajoutes.map(a=>'<p>'+esc(a.affirmation)+'</p><blockquote>'+esc(a.passage)+'</blockquote><p class="fine">'+esc(a.source)+'</p>').join('')+'</details>':'')+
  '</div>';}
function detail(id){const fs=byEvent[id];if(!fs)return '';return '<section class="audit-detail fiches-consolidees"><h3>Conséquence documentée'+(fs.length>1?'s':'')+'</h3>'+fs.map(fiche).join('')+'</section>';}
window.BasculeFiches={detail,byEvent,data:F};
})();
