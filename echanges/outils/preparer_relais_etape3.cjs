'use strict';
// Exporte les pièces déjà dans le dépôt ; aucune vérification externe implicite.
const fs=require('fs'),path=require('path'),vm=require('vm'),crypto=require('crypto'),cp=require('child_process');
const root=path.resolve(__dirname,'../..'),out=path.resolve(process.argv[2]||'');
if(!process.argv[2])throw Error('Dossier de sortie explicite requis');
if(fs.existsSync(out))throw Error('Le dossier de sortie doit être nouveau');
fs.mkdirSync(out,{recursive:true});
const c={window:{}};vm.createContext(c);
for(const f of ['atlas-v13-data.js','fiches-consolidees-data.js'])vm.runInContext(fs.readFileSync(path.join(root,'dist',f),'utf8'),c);
const data=c.window.BASCULE_DATA;
const write=(n,d)=>fs.writeFileSync(path.join(out,n),JSON.stringify(d,null,2)+'\n');
write('REGISTRE-ACTEURS-DETAILLE.json',data.actors);
write('REFERENCES-DES-GRANDEURS.json',data.references);
write('FICHES-EFFECTIVEMENT-INTEGREES.json',c.window.BASCULE_FICHES);
write('ACTEURS-PAR-EVENEMENT.json',Object.fromEntries(Object.entries(data.events).map(([id,e])=>[id,e.acteurs||[]])));
for(const [src,dest]of [['dist/exports-v13/observatoire.json','REFERENCE-EVENEMENTS.json'],['echanges/REFERENCE.json','REFERENCE-GELEE.json'],['echanges/MATRICE-REALISATION.csv','MATRICE-DEPOT.csv'],['echanges/retours/2026-11-29-publication-cloture/PREUVE-PUBLICATION.json','PREUVE-PUBLICATION.json']])fs.copyFileSync(path.join(root,src),path.join(out,dest));
const hashes={};for(const n of fs.readdirSync(out))hashes[n]=crypto.createHash('sha256').update(fs.readFileSync(path.join(out,n))).digest('hex');
write('INVENTAIRE-ET-PROVENANCE.json',{commit_cap:cp.execFileSync('git',['rev-parse','HEAD'],{cwd:root,encoding:'utf8'}).trim(),date:'2026-11-29',empreintes:hashes,acteurs:{lignes:data.actors.length,avec_url:data.actors.filter(a=>a.url_source_du_nom).length,avec_url_et_date:data.actors.filter(a=>a.url_source_du_nom&&a.date_de_verification).length,statut:'Champs du registre exportés, titulaires non revérifiés par cet export.'},rendu:{disponible:false,raison:'RENDU-AFFICHE.json Chromium actualisé non présent dans le dépôt. Les captures du cycle Opus précèdent les dernières corrections ; ne pas les qualifier de rendu actuel.'}});
console.log('Pièces exportées : '+fs.readdirSync(out).length+' ; aucun rendu Chromium actuel inventé.');
