// Ouvre un dossier en local, photographie chaque page en téléphone et en ordinateur, signale les défauts.
// Usage : node voir.cjs <dossier> [/page ...]   Options : SORTIE=dossier ; les appels /api répondent 503 (pas de données) ; ENTIER=1 : page entière.
// Dans un autre cas (serveur déjà lancé) : node voir.cjs http://127.0.0.1:PORT [/page ...]
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os');
const { chromium } = require('playwright');
const [cible, ...pages] = process.argv.slice(2);
if (!cible) { console.error('usage : node voir.cjs <dossier|url> [/page ...]'); process.exit(2); }
const sortie = process.env.SORTIE || fs.mkdtempSync(path.join(os.tmpdir(), 'ecran-'));
const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.woff2': 'font/woff2' };
const serveur = http.createServer((q, r) => {
  let p = decodeURIComponent(new URL(q.url, 'http://x').pathname);
  if (/^\/(api|general)\//.test(p) || p === '/session') { r.statusCode = 503; return r.end('{}'); }
  let f = path.join(path.resolve(cible), path.normalize(p));
  if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
  if (!fs.existsSync(f) && fs.existsSync(f + '.html')) f += '.html';
  if (!fs.existsSync(f)) { r.statusCode = 404; return r.end('introuvable'); }
  r.setHeader('content-type', types[path.extname(f)] || 'application/octet-stream');
  fs.createReadStream(f).pipe(r);
});
(async () => {
  let base = cible;
  if (!/^https?:/.test(cible)) { await new Promise(ok => serveur.listen(0, '127.0.0.1', ok)); base = 'http://127.0.0.1:' + serveur.address().port; }
  const nav = await chromium.launch();
  let defauts = 0;
  for (const page of pages.length ? pages : ['/']) for (const [nom, w, h] of [['tel', 390, 844], ['ordi', 1536, 728]]) {
    const o = await nav.newPage({ viewport: { width: w, height: h } });
    const soucis = [];
    o.on('pageerror', e => soucis.push('erreur JS : ' + e.message));
    o.on('response', x => { if (x.status() >= 400 && x.url().startsWith(base) && !/^\/(api\/|general\/|session$|favicon)/.test(new URL(x.url()).pathname)) soucis.push(x.status() + ' ' + x.url().slice(base.length)); });
    const rep = await o.goto(base + page, { waitUntil: 'load' });
    if (rep && rep.status() >= 400) soucis.push('page ' + rep.status());
    await o.waitForTimeout(1500);
    const large = await o.evaluate(() => document.documentElement.scrollWidth);
    const ou = new URL(o.url()).pathname, texte = (await o.evaluate(() => document.body.innerText)).trim();
    if (ou.startsWith('/api/')) soucis.push('la page part vers ' + ou);
    if (texte.length < 40) soucis.push('écran presque vide : « ' + texte + ' »');
    if (large > w) soucis.push(`défile en largeur : ${large} px pour ${w}`);
    const image = path.join(sortie, (page.replace(/[^a-z0-9]+/gi, '-').replace(/^-|-$/g, '') || 'accueil') + '-' + nom + '.png');
    await o.screenshot({ path: image, fullPage: !!process.env.ENTIER });
    console.log(`${page} ${nom} : ${soucis.length ? [...new Set(soucis)].join(' | ') : 'rien à signaler'}\n  ${image}`);
    defauts += soucis.length;
    await o.close();
  }
  await nav.close(); serveur.close();
  process.exitCode = defauts ? 1 : 0;
})();
