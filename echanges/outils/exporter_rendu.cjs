// Exporte le rendu réellement affiché (Chromium) de la version intégrée : cartes et détails des 220 fiches,
// par emplacement, plus des captures ordinateur et téléphone. Pour la contre-lecture de Fable (sens) et Codex (lecture).
// Usage, depuis bascule-ia/ : serveur sur dist/ (port 8765), puis node echanges/outils/exporter_rendu.cjs <commit>
// BASCULE_RENDU_SORTIE choisit le dossier de sortie (hors Git : l'export reproduit une adresse bibliographique que le scanner prend pour une clé).
// Les détails repliés (<details>) sont exportés à part avec leur état : innerText omet le contenu d'un détail fermé.
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const { chromium, devices } = require('playwright');
const ROOT = path.resolve(__dirname, '../..');
const URL = process.env.BASCULE_URL || 'http://localhost:8765/exploration-detaillee.html';
const OUT = process.env.BASCULE_RENDU_SORTIE || path.join(ROOT, 'echanges/retours/2026-11-29-rendu-integre');
const DATE = process.env.BASCULE_DATE || '2026-11-29';
const RENDU = ['exploration-detaillee.html', 'atlas.js', 'atlas-v13-data.js', 'consequences-audit-data.js', 'consequences-lecture.js', 'corrections-finales-data.js', 'corrections-finales-lecture.js', 'atlas-lecture.js', 'fiches-consolidees-data.js', 'fiches-consolidees-lecture.js', 'atlas.css', 'atlas-reading.css', 'atlas-consequences.css'];
const sha = f => crypto.createHash('sha256').update(fs.readFileSync(path.join(ROOT, 'dist', f))).digest('hex');
const shaAbs = f => crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
const propre = s => s.replace(/[ \t]+\n/g, '\n').replace(/\n{3,}/g, '\n\n').trim();
(async () => {
  fs.mkdirSync(path.join(OUT, 'captures'), { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 1000 } });
  const errs = [], charges = new Set(); p.on('pageerror', e => errs.push(e.message));
  p.on('response', r => { const u = new globalThis.URL(r.url()); if (u.origin === new globalThis.URL(URL).origin) charges.add(decodeURIComponent(u.pathname).replace(/^\//, '') || 'index.html'); });
  await p.goto(URL + '#consequences', { waitUntil: 'networkidle' });
  // Cartes : une occurrence par événement, relevée dans la vue de sa première thématique, événements déployés.
  const cartes = await p.evaluate(() => {
    const A = window.BasculeAtlas, out = {};
    const vues = window.BASCULE_DATA.thematiques.map(t => ['paths', t.id]).concat([['extension', null]]);
    for (const [v, th] of vues) {
      if (v === 'extension') A.setView('extension'); else { A.setView('paths'); A.setTheme(th); }
      const all = document.getElementById('all-events'); if (all && !/Réduire/.test(all.textContent)) all.click();
      for (const row of document.querySelectorAll('.event-row')) {
        const id = row.dataset.event; if (out[id]) continue;
        out[id] = { vue: v === 'extension' ? 'propositions séparées' : th, carte: row.innerText };
      }
    }
    return out;
  });
  const fiches = {};
  for (const id of await p.evaluate(() => [...window.BasculeAtlas.eventMap.keys()])) {
    const r = await p.evaluate(id => {
      const A = window.BasculeAtlas, e = A.eventMap.get(id).e; A.eventDetails(id);
      const body = document.getElementById('dialog-body');
      const part = sel => { const n = body.querySelector(sel); return n ? n.innerText : ''; };
      const fiche = [...body.querySelectorAll('.audit-detail')].map(n => n.innerText);
      const replies = [...body.querySelectorAll('details')].map(d => ({ resume: d.querySelector('summary') ? d.querySelector('summary').textContent.trim() : '', ouvert_par_defaut: d.open,
        texte_complet: [...d.childNodes].filter(n => n.nodeName !== 'SUMMARY').map(n => n.textContent).join('\n').trim(), fiche: d.closest('[data-fiche]') ? d.closest('[data-fiche]').dataset.fiche : '' }));
      const fichesAff = [...body.querySelectorAll('[data-fiche]')].map(n => n.dataset.fiche);
      const reste = body.cloneNode(true); reste.querySelectorAll('#detail-probability,#detail-impacts,#detail-actors,.audit-detail').forEach(n => n.remove());
      return { titre: document.getElementById('dialog-title').innerText, etat: e.etat, probabilite: part('#detail-probability'), qui_combien_quand: part('#detail-impacts'),
               acteurs: part('#detail-actors'), contexte_corrections_fiches: fiche, autres_blocs: reste.innerText, fiches_consolidees: fichesAff, details_replies: replies };
    }, id);
    for (const k of Object.keys(r)) if (typeof r[k] === 'string') r[k] = propre(r[k]); r.contexte_corrections_fiches = r.contexte_corrections_fiches.map(propre);
    r.details_replies = r.details_replies.map(d => ({ ...d, texte_complet: propre(d.texte_complet), absent_de_innerText: !d.ouvert_par_defaut && !r.contexte_corrections_fiches.concat(r.autres_blocs).join('\n').includes(propre(d.texte_complet).slice(0, 60)) }));
    fiches[id] = { ...(cartes[id] ? { emplacement_carte: cartes[id].vue, carte: propre(cartes[id].carte) } : { emplacement_carte: 'aucune carte relevée' }), detail: r };
  }
  // Captures : ordinateur et téléphone, sur les trois parcours de contrôle et une fiche de conséquence.
  const plans = [['emploi', '#emploi', 'EVT-EMP-A8'], ['pilotage', '#activites', 'EVP-PAS2-D1'], ['service-public', '#consequences', 'EVT-EMP-C4'], ['fiche-solitude', '#liens', 'EVT-LIE-B2']];
  const tel = await b.newContext({ ...devices['iPhone 13'] }); const pt = await tel.newPage();
  for (const [nom, vue, id] of plans) {
    for (const [cible, suffixe] of [[p, 'ordinateur'], [pt, 'telephone']]) {
      await cible.goto('about:blank'); await cible.goto(URL + vue, { waitUntil: 'networkidle' }); await cible.waitForTimeout(400);
      await cible.evaluate(() => { const all = document.getElementById('all-events'); if (all && !/Réduire/.test(all.textContent)) all.click(); const r = document.querySelector('.event-row'); if (r) r.scrollIntoView({ block: 'start' }); });
      await cible.waitForTimeout(300);
      await cible.screenshot({ path: path.join(OUT, 'captures', nom + '-vue-' + suffixe + '.png') });
      await cible.goto('about:blank'); await cible.goto(URL + '#' + id, { waitUntil: 'networkidle' }); await cible.waitForTimeout(400);
      await cible.screenshot({ path: path.join(OUT, 'captures', nom + '-detail-' + suffixe + '.png') });
      const fiche = await cible.$('.fiches-consolidees'); if (fiche) { await fiche.scrollIntoViewIfNeeded(); await cible.waitForTimeout(200); await cible.screenshot({ path: path.join(OUT, 'captures', nom + '-fiche-' + suffixe + '.png') }); }
    }
  }
  // Contrôle de complétude : chaque fiche consolidée, ses bénéficiaires et pénalisés et ses passages complémentaires doivent figurer dans le relevé.
  const F = await p.evaluate(() => window.BASCULE_FICHES.fiches.map(f => ({ id: f.id, ev: f.evenements, b: f.beneficiaires || '', pe: f.penalises || '', sb: f.statut_du_benefice || '', sp: f.statut_du_prejudice || '', aj: (f.passages_ajoutes || []).map(a => a.passage) })));
  const manque = [];
  for (const f of F) {
    const evs = f.ev.filter(e => fiches[e]);
    if (!evs.some(e => fiches[e].detail.fiches_consolidees.includes(f.id))) manque.push(f.id + ' : fiche absente');
    const txt = evs.map(e => fiches[e].detail.contexte_corrections_fiches.join('\n')).join('\n');
    for (const [k, v] of [['bénéficiaires', f.b], ['pénalisés', f.pe], ['statut du bénéfice', f.sb], ['statut du préjudice', f.sp]]) if (v && !txt.includes(propre(v).slice(0, 50))) manque.push(f.id + ' : ' + k + ' absent');
    const rep = evs.flatMap(e => fiches[e].detail.details_replies).map(d => d.texte_complet).join('\n');
    for (const a of f.aj) if (!rep.includes(propre(a).slice(0, 50))) manque.push(f.id + ' : passage complémentaire absent');
  }
  const controle = { fiches_consolidees: F.length, fiches_relevees: F.filter(f => f.ev.some(e => fiches[e] && fiches[e].detail.fiches_consolidees.includes(f.id))).length,
    avec_beneficiaires_et_penalises: F.filter(f => f.b && f.pe).length, passages_complementaires: F.reduce((n, f) => n + f.aj.length, 0),
    details_replies_releves: Object.values(fiches).reduce((n, f) => n + f.detail.details_replies.length, 0), manques: manque };
  const outils = ['echanges/outils/exporter_rendu.cjs', 'echanges/outils/controler_parcours.cjs', 'echanges/outils/construire_fiches.py'];
  const meta = { date: DATE, nature: 'rendu local', adresse_origine: URL, commit: process.argv[2] || 'non précisé', adresse: URL, controle,
    fichiers_charges_par_le_navigateur_sha256: Object.fromEntries([...charges].sort().filter(f => fs.existsSync(path.join(ROOT, 'dist', f.split('?')[0]))).map(f => [f, sha(f.split('?')[0])])),
    outils_sha256: Object.fromEntries(outils.map(f => [f, shaAbs(path.join(ROOT, f))])), reference_sha256: JSON.parse(fs.readFileSync(path.join(ROOT, 'echanges/REFERENCE.json'), 'utf8')).sha256,
    fichiers_de_rendu_sha256: Object.fromEntries(RENDU.map(f => [f, sha(f)])), erreurs_javascript: errs,
    lecture: 'Textes relevés dans le DOM de Chromium (innerText), détails ouverts un par un. innerText omet le contenu des sections repliées (details fermés) : leur texte complet est relevé à part dans details_replies, avec ouvert_par_defaut et absent_de_innerText. Ce rendu ne juge pas le sens des sources.' };
  fs.writeFileSync(path.join(OUT, 'RENDU-AFFICHE.json'), JSON.stringify({ meta, fiches }, null, 1));
  console.log(Object.keys(fiches).length + ' fiches exportées, ' + Object.values(fiches).filter(f => f.carte).length + ' cartes, erreurs JS : ' + errs.length + ' ; contrôle : ' + JSON.stringify(controle));
  if (manque.length || errs.length) process.exitCode = 1;
  await b.close();
})();
