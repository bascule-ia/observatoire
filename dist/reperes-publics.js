'use strict';
(()=>{
const constitution='https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000571356';
const initiative='https://www.assemblee-nationale.fr/dyn/synthese/fonctionnement-assemblee-nationale/travail-legislatif/l-initiative-parlementaire';
const medicaments='https://www.ema.europa.eu/en/about-us/what-we-do/authorisation-medicines';
const amodei='https://darioamodei.com/essay/machines-of-loving-grace';
function contexteLegislatif(e){
  if(!e||!/^France\b/i.test(e.ter||''))return null;
  const loi=/\b(loi|lois|législat\w*|promulgu\w*)\b/i.test(e.d||'');
  const gouvernement=(e.act||[]).some(a=>/ministre|gouvernement/i.test(a.r||''));
  return loi||gouvernement?{loi,reglement:/\bdécret\b/i.test(e.d||''),budget:/loi de finances/i.test(e.d||'')}:null;
}
function carteLegislative(e){const c=contexteLegislatif(e);if(!c)return '';
 return '<div class="node" role="button" tabindex="0" data-f="legislation:"><span class="tag2">'+(c.loi?'Pour la voie législative':'Si le chemin passe par une loi')+'</span><h4>Qui propose ?</h4><p>'+(c.budget?'Gouvernement : projet de loi de finances. Députés et sénateurs : amendements dans le cadre prévu.':'Premier ministre : projets de loi. Députés et sénateurs : propositions de loi et amendements.')+'</p><h4>Qui adopte la loi ?</h4><p>Le Parlement : Assemblée nationale et Sénat, selon la procédure applicable.</p>'+(c.reglement?'<p class="lim">Un décret relève du pouvoir réglementaire : il ne suit pas le vote d’une loi.</p>':'')+'</div>';
}
function detailLegislatif(){return '<h3>Proposer</h3><p>L’initiative appartient au Premier ministre et aux parlementaires. Les ministres préparent et portent les textes du Gouvernement ; les députés et sénateurs peuvent déposer des propositions de loi.</p><h3>Amender et adopter</h3><p>Le Gouvernement et les parlementaires peuvent proposer des amendements. Les textes sont examinés par l’Assemblée nationale et le Sénat. En cas de désaccord, l’Assemblée peut avoir le dernier mot dans les conditions prévues par la Constitution.</p><h3>Promulguer et mettre en œuvre</h3><p>Le Président de la République promulgue les lois. Le Gouvernement et les autorités compétentes prennent les mesures d’application. Proposer, adopter et appliquer sont des pouvoirs distincts.</p><p class="lim">Les règles dépendent du texte : lois de finances, lois organiques, révisions constitutionnelles et engagement de responsabilité du Gouvernement ont des procédures particulières. Ce repère ne décrit pas la procédure européenne.</p><h3>Sources</h3><p><a href="'+constitution+'" target="_blank" rel="noopener">Constitution : articles 10, 24, 39, 44, 45 et 49</a></p><p><a href="'+initiative+'" target="_blank" rel="noopener">Assemblée nationale : l’initiative parlementaire</a></p>';}
const sante={
 id:'SC-004',titre:'Découvertes accélérées et nouveaux traitements',
 auteur:'Dario Amodei, dirigeant d’Anthropic',
 resume:'Dario Amodei envisage des avancées radicales contre la plupart des cancers et dans la prévention d’Alzheimer, grâce à une accélération de la recherche par une IA puissante.',
 horizon:'Dans son essai de 2024, les cinq à dix ans commencent après l’arrivée d’une IA puissante, pas à la date d’aujourd’hui.',
 limite:'Il s’agit d’une hypothèse de l’auteur, intéressé au développement de l’IA, pas d’un résultat clinique ni d’une garantie. Il distingue la prévention d’Alzheimer de la réparation des lésions existantes.',
 source:amodei,
 detail(){return '<p>'+this.resume+'</p><h3>Horizon conditionnel</h3><p>'+this.horizon+'</p><h3>Probabilité</h3><p>L’auteur ne donne pas de probabilité chiffrée pour ce scénario.</p><h3>Ce qui permettrait de l’observer</h3><p>De nouvelles pistes biologiques, puis des essais cliniques concluants, des traitements autorisés et un accès effectif aux soins. Une découverte ne suffit pas à établir un bénéfice pour les patients.</p><h3>Conséquences possibles</h3><p>Moins de maladie et davantage d’années en bonne santé ; transformation des besoins de soins et de l’accompagnement. L’accès, le prix, les effets indésirables et les inégalités restent des questions décisives. Ces conséquences sont des hypothèses, sans ampleur établie ici.</p><h3>Limites</h3><p>'+this.limite+'</p><h3>Sources</h3><p><a href="'+amodei+'" target="_blank" rel="noopener">Dario Amodei — Machines of Loving Grace, octobre 2024</a></p><p><a href="'+medicaments+'" target="_blank" rel="noopener">Agence européenne des médicaments — autorisation des médicaments</a></p>';}
};
const transparence=[
{id:'EVT-TR-A',t:'Une expertise accessible et vérifiable',d:'Des non-spécialistes analysent des données et peuvent remonter aux sources.',b:'Comprendre et discuter les décisions avec des éléments vérifiables.',r:'Un accès technique peut rester sans effet sur la décision.'},
{id:'EVT-TR-B',t:'Des outils diffusés, des données restreintes',d:'L’analyse se diffuse, mais l’accès aux données transversales reste réservé.',b:'Protéger des informations sensibles et organiser les responsabilités.',r:'Maintenir une asymétrie de compréhension et de pouvoir.'},
{id:'EVT-TR-C',t:'Une transparence à sens unique',d:'L’organisation analyse les personnes sans leur offrir une vérification équivalente.',b:'Mieux repérer certains problèmes de fonctionnement.',r:'Accroître la surveillance et rendre la contestation difficile.'},
{id:'EVT-TR-D',t:'Une fausse impression de vérité',d:'Une analyse convaincante paraît fiable alors que ses résultats peuvent être faux.',b:'Rendre une analyse accessible si elle est correctement vérifiée.',r:'Décider avec assurance sur une erreur ou une explication trompeuse.'}
];
window.BasculeReperes={contexteLegislatif,carteLegislative,detailLegislatif,sante,transparence};
})();
