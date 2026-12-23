// Images de partage 1200×630 (og:image) : une par langue pour le site, une par dossier de dist/sujets/ et par article.
// Usage (Playwright installé) : node echanges/outils/apercu/generer.cjs [AAAA-MM-JJ] [--tout]
// Sans --tout, une page qui a déjà son image la garde. Nom daté : changer de nom force les messageries à reprendre l'image.
// Le nuage est celui de l'accueil : un point par événement, rangé par probabilité (dist/accueil-vivant-data.js).
// Ensuite : python3 -B echanges/outils/ouvrir_referencement.py, qui choisit pour chaque page l'image la plus récente.
const fs = require('node:fs'), path = require('node:path'), {pathToFileURL} = require('node:url');
let pw; try { pw = require('playwright'); } catch { pw = require(require('node:child_process').execSync('npm root -g').toString().trim() + '/playwright'); }
const DIST = path.resolve(__dirname, '../../../dist'), SORTIE = path.join(DIST, 'partage');
const tout = process.argv.includes('--tout');
const jour = process.argv.slice(2).find(a => /^\d{4}-\d\d-\d\d$/.test(a)) || new Date().toLocaleDateString('sv', {timeZone: 'Europe/Paris'});
const T = {
  fr: {par: 'par Clément RICHIN', titre: 'Avant de décider, voyez ce que l’IA peut changer.', sujets: 'Dossier', articles: 'Article', peu: '← peu probable', tres: 'très probable →'},
  en: {par: 'by Clément RICHIN', titre: 'Before deciding, see what AI can change.', sujets: 'Topic file', articles: 'Article', peu: '← unlikely', tres: 'very likely →'},
};
const texte = h => h.replace(/<[^>]+>/g, '').replace(/&#x27;|&#39;/g, '’').replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/'/g, '’').trim();

(async () => {
  global.window = {}; eval(fs.readFileSync(path.join(DIST, 'accueil-vivant-data.js'), 'utf8'));
  const points = window.BASCULE_ACCUEIL.ev.map(e => [e.p, e.w]);
  fs.mkdirSync(SORTIE, {recursive: true});
  const cartes = [];
  for (const lang of ['fr', 'en']) {
    cartes.push({nom: 'bascule-ia', lang, k: '', titre: T[lang].titre, cell: 19});
    for (const rubrique of ['sujets', 'articles']) {
      const d = path.join(DIST, lang === 'en' ? 'en' : '', rubrique);
      if (!fs.existsSync(d)) continue;
      for (const f of fs.readdirSync(d).filter(f => f.endsWith('.html') && f !== 'index.html')) {
        const h1 = fs.readFileSync(path.join(d, f), 'utf8').match(/<h1[^>]*>([\s\S]*?)<\/h1>/);
        if (!h1) throw new Error('Sans <h1> : ' + f);
        cartes.push({nom: rubrique + '-' + f.slice(0, -5), lang, k: T[lang][rubrique], titre: texte(h1[1]), cell: 13});
      }
    }
  }
  const nav = await pw.chromium.launch(), page = await nav.newPage({viewport: {width: 1200, height: 630}});
  await page.goto(pathToFileURL(path.join(__dirname, 'carte-apercu.html')).href);
  let faites = 0;
  for (const c of cartes) {
    const prefixe = `${c.nom}-${c.lang}-`;
    if (!tout && fs.readdirSync(SORTIE).some(f => f.startsWith(prefixe) && /^\d{4}-\d\d-\d\d\.png$/.test(f.slice(prefixe.length)))) continue;
    const pb = await page.evaluate(async ({c, t, points}) => {
      const $ = s => document.querySelector(s), n = $('.n'), h1 = $('h1');
      document.documentElement.lang = c.lang;
      $('.par').textContent = t.par; $('.k').textContent = c.k; h1.textContent = c.titre;
      $('.s').children[0].textContent = t.peu; $('.s').children[1].textContent = t.tres;
      // Même rangement que l'accueil : colonnes de 5 %, deux points de front.
      const bw = 1072 / 21, g = Math.round(c.cell * .16), cols = {}; let haut = 0;
      points.forEach(([p, w]) => (cols[Math.round(p / 5)] ||= []).push(w));
      n.replaceChildren(...Object.entries(cols).flatMap(([b, l]) => l.map((w, i) => {
        const e = document.createElement('i'), y = Math.floor(i / 2) * c.cell;
        if (w) e.className = 'fb';
        e.style.cssText = `left:${b * bw + (bw - 2 * c.cell) / 2 + (i % 2) * c.cell}px;bottom:${y + 4}px;width:${c.cell - g}px;height:${c.cell - g}px`;
        haut = Math.max(haut, y + c.cell); return e;
      })));
      n.style.height = haut + 6 + 'px';
      await Promise.all(['900 60px Archivo', '500 20px Archivo', '700 20px Archivo', '700 20px "Archivo Narrow"'].map(f => document.fonts.load(f, 'É')));
      const corps = $('.corps');
      let px = 92; do h1.style.fontSize = --px + 'px'; while (px > 40 && (h1.offsetHeight + (c.k ? 37 : 0) > corps.clientHeight - 36 || h1.scrollWidth > h1.clientWidth || h1.offsetHeight > px * .98 * 3.2));
      return document.fonts.check('900 60px Archivo') && [...document.fonts].some(f => f.family.replace(/"/g, '') === 'Archivo' && f.status === 'loaded') && px > 40 ? '' : 'police absente ou titre trop long';
    }, {c, t: T[c.lang], points});
    if (pb) throw new Error(c.nom + ' : ' + pb);
    await page.screenshot({path: path.join(SORTIE, prefixe + jour + '.png')});
    faites++;
  }
  await nav.close();
  console.log(`${faites} image(s) produite(s) sur ${cartes.length} dans dist/partage/`);
})();
