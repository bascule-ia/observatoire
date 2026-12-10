const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '../..');
const output = path.join(root,'dist');
const route = rel => rel === 'index.html' ? '/' : '/' + rel.replace(/\.html$/,'');
const skip = /^(?:audit-consequences|corrections-finales|fiches-consolidees|exports-v\d+|observation-accords)\//;
const pages = [];
function visit(dir) {
  for (const item of fs.readdirSync(dir,{withFileTypes:true})) {
    const file = path.join(dir,item.name);
    const rel = path.relative(output,file).replace(/\\/g,'/');
    if (skip.test(rel + (item.isDirectory()?'/':''))) continue;
    if (item.isDirectory()) { visit(file); continue; }
    if (!rel.endsWith('.html')) continue;
    const html = fs.readFileSync(file,'utf8');
    if (!/<\/head>/i.test(html)) continue;
    pages.push(route(rel));
    if (!html.includes('/audience-bascule.js')) {
      const label = /<html\b[^>]*\blang=["']en\b/i.test(html) ? 'Audience measurement' : 'Mesure d’audience';
      fs.writeFileSync(file,html.replace(/<\/head>/i,'<script defer src="/audience-bascule.js"></script>\n$&')
        .replace(/<\/body>/i,'<p style="text-align:center;font-size:.8rem;margin:1.2rem"><a href="/confidentialite">'+label+'</a></p>\n$&'));
    }
  }
}
visit(output);
const catalogs = ['metiers.json','metiers-en.json'].map(f => JSON.parse(fs.readFileSync(path.join(output,'data',f),'utf8')));
const jobs = [...new Set(catalogs.flatMap(c => c.m.map(x=>x[0])))].sort();
fs.writeFileSync(path.join(root,'functions','audience-dimensions.mjs'),
  'export const pages = '+JSON.stringify(pages.sort())+';\nexport const jobs = '+JSON.stringify(jobs)+';\n');
console.log(pages.length+' pages, '+jobs.length+' libellés de métiers');
