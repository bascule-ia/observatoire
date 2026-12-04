// Contrôle des trois parcours dans un vrai navigateur (Chromium, Playwright), sur la copie bascule-ia/dist/.
// Usage, depuis bascule-ia/ : python3 -m http.server 8765 --directory dist & ; node echanges/outils/controler_parcours.cjs
// Écrit echanges/retours/CONTROLE-PARCOURS-<date>.csv. Contrôle présence, cohérence carte/détail/export et absence
// des valeurs retirées ; il ne juge pas le sens des sources.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '../..');
const URL = process.env.BASCULE_URL || 'http://localhost:8765/exploration-detaillee.html';
const DATE = process.env.BASCULE_DATE || '2026-11-29';
const raw = JSON.parse(fs.readFileSync(path.join(ROOT, 'dist/exports-v13/observatoire.json'), 'utf8')).evenements;
const REEX = Object.fromEntries(fs.readFileSync(path.join(ROOT, 'dist/exports-v13/estimations_reexaminees.csv'), 'utf8').trim().split('\n').slice(1).map(l => l.split(';')).map(c => [c[0], Number(c[3])]));
const PARCOURS = [
  { id: 'emploi', etapes: [{ vue: 'paths', theme: 'TH-EMPLOI' }] },
  { id: 'pilotage', etapes: [{ vue: 'activity', fonction: 'FN-DIRECTION' }, { vue: 'paths', theme: 'TH-ORGANISATIONS' }] },
  { id: 'service-public', evenements: ['EVT-EMP-A7', 'EVT-EMP-C4', 'EVT-ORG-A3', 'EVT-EDU-C2'] },
];
// Empreinte des fichiers du site qui font le rendu : le rapprochement refuse un contrôle périmé.
const crypto = require('crypto');
const RENDU = ['exploration-detaillee.html', 'atlas.js', 'atlas-v13-data.js', 'consequences-audit-data.js', 'consequences-lecture.js', 'corrections-finales-data.js', 'corrections-finales-lecture.js', 'atlas-lecture.js', 'fiches-consolidees-data.js', 'fiches-consolidees-lecture.js'];
const empreinte = () => { const h = crypto.createHash('sha256'); for (const f of RENDU) h.update(f + '\0').update(fs.readFileSync(path.join(ROOT, 'dist', f))); return h.digest('hex'); };
const fmt = v => new Intl.NumberFormat('fr-FR', { maximumFractionDigits: 2 }).format(v);
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1300, height: 900 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(URL + '#consequences', { waitUntil: 'networkidle' });
  // Généralisation : chaque thématique (14) et chaque fonction d'activité, donc ses 43 pratiques.
  const liste = await p.evaluate(() => ({ th: window.BASCULE_DATA.thematiques.map(t => t.id), fn: window.BASCULE_DATA.activity.map(f => f.id), pr: window.BASCULE_DATA.activity.flatMap(f => f.pratiques.map(p => [f.id, p.id])) }));
  for (const th of liste.th) PARCOURS.push({ id: 'thematique ' + th, etapes: [{ vue: 'paths', theme: th }] });
  for (const fn of liste.fn) PARCOURS.push({ id: 'activite ' + fn, etapes: [{ vue: 'activity', fonction: fn }] });
  PARCOURS.push({ id: 'propositions separees', etapes: [{ vue: 'extension' }] });
  for (const [fn, pr] of liste.pr) PARCOURS.push({ id: 'pratique ' + pr, etapes: [{ vue: 'activity', fonction: fn, pratique: pr }] });
  const lignes = [['parcours', 'evenement', 'carte_visible', 'titre_coherent', 'probabilite_carte_detail_export', 'issue_nommee', 'valeurs_retirees_absentes', 'historique_present', 'sans_erreur_de_rendu', 'fiche_et_notes_affichees', 'resultat', 'detail']];
  for (const pc of PARCOURS) {
    let ids = pc.evenements || [], visibles = new Set();
    for (const et of pc.etapes || []) {
      const r = await p.evaluate(et => {
        const A = window.BasculeAtlas;
        if (et.vue === 'activity') { A.setView('activity'); const s = document.getElementById('function-select'); s.value = et.fonction; s.dispatchEvent(new Event('change')); if (et.pratique) { const q = document.getElementById('practice-select'); q.value = et.pratique; q.dispatchEvent(new Event('change')); } }
        else if (et.vue === 'extension') { A.setView('extension'); }
        else { A.setView('paths'); A.setTheme(et.theme); }
        const all = document.getElementById('all-events'); if (all && !/Réduire/.test(all.textContent)) all.click();
        return { ids: A.visibleItems().map(x => x.e.id), cartes: [...document.querySelectorAll('.prob-card')].map(c => c.dataset.open) };
      }, et);
      ids = [...new Set([...ids, ...r.ids])]; r.cartes.forEach(c => visibles.add(c));
    }
    for (const id of ids) {
      const r = await p.evaluate(id => {
        const A = window.BasculeAtlas, C = window.BasculeCorrections, item = A.eventMap.get(id), e = item.e;
        A.eventDetails(id);
        const body = document.getElementById('dialog-body'), html = body.innerHTML, text = body.innerText;
        const big = body.querySelector('.bigprob')?.textContent || '';
        const tables = [...body.querySelectorAll('.impact-table')].map(t => t.innerText).join('\n');
        const retirees = C.data.corrections.filter(c => c.evenement === id && /grandeur/.test(c.champ) && c.ancien_texte_exact !== c.nouveau_texte_exact).map(c => c.ancien_texte_exact);
        const issues = (e.raw && e.raw.estimations_par_seuil) || [];
        const carte = [...document.querySelectorAll('.prob-card')].find(c => c.dataset.open === id);
        return { titre: document.getElementById('dialog-title').textContent === C.title(e), big, pct: (C.estimation?.(e) || e.estimation_bascule)?.centrale_pct, active: e.prevision_active,
          issues: issues.length, issueNommee: !issues.length || text.includes('Ce pourcentage porte sur'),
          retirees: retirees.filter(t => tables.includes(t)), historique: !e.prevision_active || /Construction du jugement|Historique des estimations/.test(text),
          propre: !/\[object Object\]|undefined|NaN/.test(html),
          complements: (!window.BasculeFiches?.byEvent[id] || html.includes('data-fiche=')) && !(C.data.notes[id] || []).some(n => !text.includes(n.slice(0, 60))), carteTexte: carte ? carte.querySelector('.prob-number').textContent : null };
      }, id);
      // Export de référence corrigé par les estimations réexaminées publiées à part (exports-v13/estimations_reexaminees.csv, 4 décembre 2026).
      const x = REEX[id] ?? raw[id]?.estimation_actuelle?.centrale_pct;
      const probOk = !r.active || (x != null && r.big === fmt(x) + ' %' && x === r.pct && (r.carteTexte === null || r.carteTexte === r.big));
      const ok = { carte: visibles.has(id) || !!pc.evenements, titre: r.titre, prob: probOk, issue: r.issueNommee, ret: !r.retirees.length, hist: r.historique, propre: r.propre, complements: r.complements };
      const res = Object.values(ok).every(Boolean) ? 'conforme' : 'écart';
      const det = [!ok.carte && 'carte absente de la vue', !probOk && `carte ${r.carteTexte} / détail ${r.big} / export ${x}`, r.retirees.length && 'valeur retirée affichée : ' + r.retirees.join(' ; ')].filter(Boolean).join(' | ');
      lignes.push([pc.id, id, ok.carte ? 'oui' : 'non', ok.titre ? 'oui' : 'non', probOk ? 'oui' : 'non', ok.issue ? 'oui' : 'non', ok.ret ? 'oui' : 'non', ok.hist ? 'oui' : 'non', ok.propre ? 'oui' : 'non', ok.complements ? 'oui' : 'non', res, det]);
    }
  }
  lignes.push(['empreinte_dist', empreinte(), URL, '', '', '', '', '', '', '', URL.startsWith('http://localhost') ? 'copie locale' : 'adresse externe', RENDU.join(' ')]);
  lignes.push(['erreurs_javascript', String(errs.length), '', '', '', '', '', '', '', '', errs.length ? 'écart' : 'conforme', errs.join(' | ')]);
  const out = path.join(ROOT, 'echanges/retours/CONTROLE-PARCOURS-' + DATE + '.csv');
  fs.mkdirSync(path.dirname(out), { recursive: true });
  fs.writeFileSync(out, lignes.map(l => l.map(v => /[;"\n]/.test(v) ? '"' + String(v).replace(/"/g, '""') + '"' : v).join(';')).join('\n') + '\n');
  const n = lignes.slice(1, -2); console.log(n.length + ' contrôles (' + new Set(n.map(l => l[1])).size + ' événements distincts), ' + n.filter(l => l[10] === 'conforme').length + ' conformes, erreurs JS : ' + errs.length);
  for (const l of n.filter(l => l[10] !== 'conforme')) console.log(l.join(' ; '));
  await b.close();
})();
